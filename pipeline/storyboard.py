"""Draft narration.csv and shots.csv from a script.md (Storyboard agent's first pass).

Rules (style bible Sections 4 and 6):
- Narration paragraphs become segments; duration = words / 2.5 s (150 wpm).
- Each [V: ...] note opens a visual beat; narration under it is covered by shots of
  at most MAX_SHOT seconds. Notes naming a card, stamp, board, timeline or
  witness statement become graphics ("card") shots.
- About VIDEO_SHARE of picture runtime is AI video, chosen first from notes with
  motion words; the rest are treated stills (slow push-in).
The draft is reviewed by the Storyboard agent and QC; it is not final.
"""
import csv
import re
from pathlib import Path

from .config import PRICES

MAX_SHOT = 6.0
MIN_SHOT = 2.0
CARD_HOLD = 8.0
VIDEO_SHARE = 0.30
WPM = 150
GRAPHIC_WORDS = ("card", "stamp", "ident", "timeline", "board", "ledger", "end screen", "title")
MOTION_WORDS = ("push-in", "pull", "slides", "rolling", "moving", "flare", "climbing", "rising", "smoke", "turning",
                "pan", "darkens", "glow", "wind", "waves", "lifts")
STYLE_SUFFIX = ("late Bronze Age Aegean, low-key motivated lighting, desaturated sea-green and charcoal palette, "
                "warm oil-lamp amber accents, fine film grain, 35mm lens, no text, no letters, no modern objects, "
                "no gore, no real person likeness")
CITE = re.compile(r"\[(?:[IVXL]+(?:, ?[IVXL]+)*|E:[^\]]*)\]")
VNOTE = re.compile(r"\[V:\s*([^\]]*)\]")


def _clean(text: str) -> str:
    text = CITE.sub("", text)
    text = text.replace("**", "").replace("*", "")
    return re.sub(r"\s+", " ", text).strip()


def parse(script_text: str):
    """Return a list of beats: {"note": str, "paras": [str]} in script order."""
    body = script_text.split("## COLD OPEN", 1)[1]
    body = body.split("\n---\n**Word count", 1)[0]
    beats = [{"note": "", "paras": []}]
    for raw in body.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line == "---":
            continue
        notes = VNOTE.findall(line)
        rest = VNOTE.sub("", line).strip()
        for n in notes:
            beats.append({"note": n.strip(), "paras": []})
        if rest:
            beats[-1]["paras"].append(_clean(rest))
    return [b for b in beats if b["note"] or b["paras"]]


def _visual_only(note: str) -> str:
    """Drop sound cues and editorial words from a note before it becomes a prompt."""
    parts = [p.strip() for p in re.split(r"(?<=\.)\s+", note) if p.strip()]
    keep = [p for p in parts if not p.lower().startswith(("sound", "black.", "hold", "cut to black"))
            and "bells" not in p.lower()]
    return " ".join(keep) or note


def _is_graphic(note: str) -> bool:
    n = note.lower()
    return any(w in n for w in GRAPHIC_WORDS) or "witness-statement" in n


def _card_text(note: str) -> str:
    m = re.search(r"\{\{W\d\}\}", note)
    if m:
        return m.group(0)
    m = re.search(r"(?:card|Card|stamp slams|title card):\s*([^.]+)", note)
    return (m.group(1) if m else note.split(".")[0])[:60].strip(" \"")


def build(script_text: str, ep_prefix="s"):
    beats = parse(script_text)
    segments, shots = [], []
    seg_n = shot_n = 0
    for b in beats:
        text = " ".join(b["paras"])
        seg_id = ""
        dur = 0.0
        if text:
            seg_n += 1
            seg_id = f"n{seg_n:03}"
            segments.append({"seg_id": seg_id, "text": text})
            dur = max(MIN_SHOT, len(text.split()) * 60 / WPM)
        else:
            dur = 4.0 if _is_graphic(b["note"]) else 3.0  # a hold with music only
        note = b["note"] or "continuation of previous scene"
        graphic = _is_graphic(note)
        if graphic:
            card_d = min(dur, CARD_HOLD)
            rest = dur - card_d
            if rest <= 0.5:
                durs = [dur]
            else:
                n_rest = int(-(-rest // MAX_SHOT))
                durs = [card_d] + [rest / n_rest] * n_rest
        else:
            n = int(-(-dur // MAX_SHOT))
            durs = [dur / n] * n
        for i, each in enumerate(durs):
            shot_n += 1
            variant = "" if i == 0 else f" (alternate angle {i})"
            shots.append({
                "shot_id": f"{ep_prefix}{shot_n:03}",
                "kind": "card" if graphic and i == 0 else "still",
                "duration_s": round(each, 2),
                "prompt": "" if graphic and i == 0 else f"{_visual_only(note)}{variant}, {STYLE_SUFFIX}",
                "model": "",
                "narration_id": seg_id if i == 0 else "",
                "text": _card_text(note) if graphic and i == 0 else "",
                "_motion": any(w in note.lower() for w in MOTION_WORDS),
            })
    # assign video to about VIDEO_SHARE of runtime, motion notes first, never cards
    total = sum(s["duration_s"] for s in shots)
    pool = sorted([s for s in shots if s["kind"] == "still"], key=lambda s: (not s["_motion"], s["shot_id"]))
    video_t = 0.0
    for s in pool:
        if video_t >= VIDEO_SHARE * total:
            break
        s["kind"] = "video"
        s["model"] = "veo31_fast_1080" if s["shot_id"].endswith(("001", "002", "003")) else "kling30_std"
        video_t += s["duration_s"]
    for s in shots:
        s.pop("_motion")
    return segments, shots


def estimate(shots, attempts_video=2.0, attempts_image=1.5):
    vid = sum(s["duration_s"] * PRICES[s["model"]] for s in shots if s["kind"] == "video") * attempts_video
    img = sum(1 for s in shots if s["kind"] == "still") * PRICES["image"] * attempts_image
    total = sum(s["duration_s"] for s in shots)
    vid_t = sum(s["duration_s"] for s in shots if s["kind"] == "video")
    return {"shots": len(shots), "runtime_min": round(total / 60, 1), "video_share": round(vid_t / total, 2),
            "stills": sum(1 for s in shots if s["kind"] == "still"), "cards": sum(1 for s in shots if s["kind"] == "card"),
            "video_usd_est": round(vid, 2), "image_usd_est": round(img, 2)}


def write(ep_dir: Path):
    segments, shots = build((ep_dir / "script.md").read_text())
    with (ep_dir / "narration.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, ["seg_id", "text"])
        w.writeheader()
        w.writerows(segments)
    with (ep_dir / "shots.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, ["shot_id", "kind", "duration_s", "prompt", "model", "narration_id", "text"])
        w.writeheader()
        w.writerows(shots)
    return estimate(shots)
