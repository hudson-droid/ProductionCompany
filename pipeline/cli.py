"""Command line: python -m pipeline smoke | render <episode_id> [--live] | frames <episode_id> | storyboard <episode_id> | weekly | autonomy."""
import argparse
import json
import shutil
import sys
from pathlib import Path

from . import assemble, config, episode, generate, ledger, qc_frames
from .media import duration, loudness

FIXTURE = Path(__file__).parent / "fixtures" / "smoke"


def render(ep_id, live=False, style="crime", ledger_path=None, root=None):
    ep_dir = episode.folder(ep_id, root)
    shots = episode.read_shots(ep_dir / "shots.csv")
    segments = episode.read_narration(ep_dir / "narration.csv")
    mock = not live
    gen_dir = ep_dir / "gen"
    shot_files = {}
    for i, s in enumerate(shots):
        if s.kind == "video":
            shot_files[s.shot_id] = generate.video(s, ep_id, gen_dir, mock, style, idx=i, ledger_path=ledger_path)
        elif s.kind == "still":
            shot_files[s.shot_id] = generate.image(s, ep_id, gen_dir, mock, style, idx=i, ledger_path=ledger_path)
    used = {s.narration_id for s in shots if s.narration_id}
    vo = {seg.seg_id: generate.narration(seg, ep_id, gen_dir, mock, style, ledger_path=ledger_path)
          for seg in segments if seg.seg_id in used}
    music = ep_dir / "music.wav"
    if mock and not music.exists():
        from .providers import MockProvider
        MockProvider().music(sum(s.duration_s for s in shots), music)
    final = assemble.master(ep_dir, shots, segments, shot_files, vo, music if music.exists() else None)
    report = {
        "master": str(final),
        "duration_s": round(duration(final), 2),
        "planned_s": sum(s.duration_s for s in shots),
        **loudness(final),
        "spend_usd_this_episode": round(ledger.episode_total(ep_id, ledger_path), 4),
    }
    lufs_ok = report["lufs"] is not None and abs(report["lufs"] - config.TARGET_LUFS) <= 1.0
    peak_ok = report["true_peak"] is not None and report["true_peak"] <= -1.0
    report["g4_levels_pass"] = bool(lufs_ok and peak_ok)
    (ep_dir / "out" / "render-report.json").write_text(json.dumps(report, indent=2))
    return report


def smoke(root=None):
    root = Path(root or config.EPISODES)
    ep_dir = root / "_smoke"
    if ep_dir.exists():
        shutil.rmtree(ep_dir)
    ep_dir.mkdir(parents=True)
    for f in ("shots.csv", "narration.csv"):
        shutil.copy(FIXTURE / f, ep_dir / f)
    report = render("_smoke", live=False, style="smoke", ledger_path=ep_dir / "out" / "ledger-smoke.csv", root=root)
    frames = qc_frames.master_frames(Path(report["master"]), ep_dir / "out" / "qc_frames")
    report["qc_frames"] = len(frames)
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pipeline")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("smoke")
    r = sub.add_parser("render")
    r.add_argument("episode")
    r.add_argument("--live", action="store_true", help="call paid APIs (needs keys); default is mock")
    r.add_argument("--style", default="crime")
    sb = sub.add_parser("storyboard", help="draft narration.csv and shots.csv from script.md")
    sb.add_argument("episode")
    fr = sub.add_parser("frames")
    fr.add_argument("episode")
    wk = sub.add_parser("weekly", help="finance part of the weekly review (reports/weekly-<date>.md)")
    wk.add_argument("--week-start", default=None, help="any date in the week (default: last week)")
    sub.add_parser("autonomy", help="autonomy review from reports/autonomy-log.csv")
    a = ap.parse_args(argv)
    if a.cmd == "smoke":
        rep = smoke()
    elif a.cmd == "storyboard":
        from . import storyboard
        rep = storyboard.write(config.EPISODES / a.episode)
    elif a.cmd == "weekly":
        from . import reports
        rep = reports.write_weekly(a.week_start)
    elif a.cmd == "autonomy":
        from . import reports
        rep = reports.write_autonomy()
    elif a.cmd == "render":
        rep = render(a.episode, a.live, a.style)
    else:
        ep_dir = config.EPISODES / a.episode
        clips = sorted((ep_dir / "gen").glob("*.mp4"))
        n = sum(len(qc_frames.clip_frames(c, ep_dir / "out" / "qc_frames")) for c in clips)
        rep = {"clip_frames": n}
    print(json.dumps(rep, indent=2))
    if rep.get("g4_levels_pass") is False:
        sys.exit(2)


if __name__ == "__main__":
    main()
