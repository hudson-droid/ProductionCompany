"""Frame extraction for the QC Inspector (sops/QC-RUBRIC.md procedure)."""
from pathlib import Path

from .media import duration, run


def clip_frames(clip: Path, out_dir: Path):
    """First, 1/3, 2/3 and last frame of a generated clip."""
    out_dir.mkdir(parents=True, exist_ok=True)
    d = duration(clip)
    paths = []
    for label, t in (("f0", 0.0), ("f1", d / 3), ("f2", 2 * d / 3), ("f3", max(0.0, d - 0.05))):
        p = out_dir / f"{clip.stem}_{label}.jpg"
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(clip), "-frames:v", "1", "-q:v", "3", str(p)])
        paths.append(p)
    return paths


def master_frames(master: Path, out_dir: Path, every_s=2.0):
    """One frame every 2 s across the master."""
    out_dir.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(master), "-vf", f"fps=1/{every_s}", "-q:v", "4",
         str(out_dir / "m_%05d.jpg")])
    return sorted(out_dir.glob("m_*.jpg"))
