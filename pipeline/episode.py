"""Episode folder template and the two production tables.

episodes/<id>/
  script.md, beat-map.md, qc.md, compliance.md   (text work)
  narration.csv   seg_id,text
  shots.csv       shot_id,kind,duration_s,prompt,model,narration_id,text
  gen/            generated clips, stills, voice (gitignored)
  out/            renders, captions, QC frames (gitignored)
"""
import csv
from dataclasses import dataclass
from pathlib import Path

from . import config

SHOT_KINDS = {"video", "still", "card"}


@dataclass
class Shot:
    shot_id: str
    kind: str
    duration_s: float
    prompt: str = ""
    model: str = ""
    narration_id: str = ""
    text: str = ""


@dataclass
class Segment:
    seg_id: str
    text: str


def folder(ep_id: str, root=None) -> Path:
    path = Path(root or config.EPISODES) / ep_id
    for sub in ("gen", "out", "out/qc_frames"):
        (path / sub).mkdir(parents=True, exist_ok=True)
    return path


def read_shots(path) -> list:
    shots = []
    with open(path, newline="") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            kind = r["kind"].strip()
            if kind not in SHOT_KINDS:
                raise ValueError(f"shots.csv line {i}: kind '{kind}' must be one of {sorted(SHOT_KINDS)}")
            dur = float(r["duration_s"])
            if not 0.5 <= dur <= 15:
                raise ValueError(f"shots.csv line {i}: duration {dur} s outside 0.5 to 15")
            if kind == "video" and not r.get("model"):
                raise ValueError(f"shots.csv line {i}: video shot needs a model")
            shots.append(Shot(r["shot_id"].strip(), kind, dur, r.get("prompt", ""), r.get("model", "").strip(),
                              r.get("narration_id", "").strip(), r.get("text", "")))
    ids = [s.shot_id for s in shots]
    if len(ids) != len(set(ids)):
        raise ValueError("shots.csv has duplicate shot_id values")
    return shots


def read_narration(path) -> list:
    with open(path, newline="") as f:
        segs = [Segment(r["seg_id"].strip(), r["text"].strip()) for r in csv.DictReader(f)]
    for s in segs:
        if "—" in s.text:
            raise ValueError(f"narration {s.seg_id}: em dash found (house rule)")
    return segs


def segment_starts(shots) -> dict:
    """Narration segment starts at the first shot that references it."""
    t, starts = 0.0, {}
    for s in shots:
        if s.narration_id and s.narration_id not in starts:
            starts[s.narration_id] = t
        t += s.duration_s
    return starts
