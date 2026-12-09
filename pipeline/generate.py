"""Generation with retries, validation and cost logging.

Every attempt is logged, including failed or discarded ones, because they
are real spend (cost model counts attempts per kept shot).
"""
from pathlib import Path

from . import config, ledger, providers
from .media import duration


def _valid_clip(path: Path, seconds: float) -> bool:
    try:
        return path.exists() and duration(path) >= seconds * 0.9
    except RuntimeError:
        return False


def video(shot, ep_id, gen_dir: Path, mock=True, style="crime", max_attempts=3, idx=0, ledger_path=None, accept=None):
    """Generate one video shot. `accept(path)` is the QC hook; default checks duration only."""
    prov = providers.get("video", mock)
    rate = 0.0 if mock else config.PRICES.get(shot.model, 0.1)
    for attempt in range(1, max_attempts + 1):
        ledger.check(ep_id, style, next_cost=rate * shot.duration_s, path=ledger_path)
        out = gen_dir / f"{shot.shot_id}_a{attempt}.mp4"
        cost = prov.video(shot.prompt, shot.duration_s, out, idx=idx) if mock else \
            prov.video(shot.prompt, shot.duration_s, out, model=shot.model, idx=idx)
        ok = _valid_clip(out, shot.duration_s) and (accept(out) if accept else True)
        ledger.log(prov.name, f"video {shot.shot_id} attempt {attempt} ({shot.model})", cost, ep_id,
                   "mock" if mock else "actual", "kept" if ok else "discarded", path=ledger_path)
        if ok:
            return out
    raise RuntimeError(f"{shot.shot_id}: no acceptable clip after {max_attempts} attempts; escalate to Showrunner")


def image(shot, ep_id, gen_dir: Path, mock=True, style="crime", max_attempts=3, idx=0, ledger_path=None):
    prov = providers.get("image", mock)
    for attempt in range(1, max_attempts + 1):
        ledger.check(ep_id, style, next_cost=0.0 if mock else config.PRICES["image"], path=ledger_path)
        out = gen_dir / f"{shot.shot_id}_a{attempt}.png"
        cost = prov.image(shot.prompt, out, idx=idx)
        ok = out.exists() and out.stat().st_size > 0
        ledger.log(prov.name, f"image {shot.shot_id} attempt {attempt}", cost, ep_id,
                   "mock" if mock else "actual", "kept" if ok else "discarded", path=ledger_path)
        if ok:
            return out
    raise RuntimeError(f"{shot.shot_id}: image failed {max_attempts} times")


def narration(seg, ep_id, gen_dir: Path, mock=True, style="crime", ledger_path=None):
    prov = providers.get("tts", mock)
    est = 0.0 if mock else config.PRICES["voice_per_1k_chars"] * len(seg.text) / 1000
    ledger.check(ep_id, style, next_cost=est, path=ledger_path)
    out = gen_dir / f"vo_{seg.seg_id}.{'wav' if mock else 'mp3'}"
    cost = prov.tts(seg.text, out)
    ledger.log(prov.name, f"narration {seg.seg_id} ({len(seg.text)} chars)", cost, ep_id,
               "mock" if mock else "actual", path=ledger_path)
    return out
