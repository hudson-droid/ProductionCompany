"""Thin ffmpeg/ffprobe helpers."""
import json
import subprocess


def run(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(map(str, cmd))}\n{proc.stderr[-2000:]}")
    return proc


def duration(path) -> float:
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)]).stdout
    return float(json.loads(out)["format"]["duration"])


def loudness(path) -> dict:
    """Measure integrated loudness and true peak with ebur128."""
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-filter_complex",
                          "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    summary = err[err.rfind("Summary:"):]
    integ = peak = None
    for line in summary.splitlines():
        line = line.strip()
        if line.startswith("I:"):
            integ = float(line.split()[1])
        if line.startswith("Peak:"):
            peak = float(line.split()[1])
    return {"lufs": integ, "true_peak": peak}
