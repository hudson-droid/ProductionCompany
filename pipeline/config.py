"""Paths, prices and provider settings.

Prices mirror models/cost_model.py (SOURCED there; see research/ai-tool-pricing.md).
Provider endpoints and model IDs marked UNVERIFIED must be confirmed on the
Mac Mini (Day 13) and after the bake-off (Day 10) before real spend.
"""
import os
from pathlib import Path

ROOT = Path(os.environ.get("STUDIO_ROOT", Path(__file__).resolve().parent.parent))
EPISODES = ROOT / "episodes"
LEDGER = ROOT / "finance" / "ledger.csv"

# Governance Section 9
MONTHLY_BUDGET_USD = float(os.environ.get("STUDIO_MONTHLY_BUDGET", "1500"))
ALERT_SHARE = 0.75
STOP_SHARE = 1.00
EPISODE_CAP_MULTIPLIER = 1.5
# Budgeted cost per episode by style (docs/02-COST-MODEL.md, ESTIMATED)
STYLE_EPISODE_BUDGET = {"crime": 134.0, "doc": 183.0, "smoke": 1.0}

# Render spec (style bible Section 6, QC rubric G4/G5)
WIDTH, HEIGHT, FPS = 1920, 1080, 24
TARGET_LUFS, TRUE_PEAK = -14.0, -1.5
MUSIC_DUCK_DB = 20

# $ per second of generated video, per image, per 1k characters (SOURCED in cost model)
PRICES = {
    "kling30_std": 0.084,
    "veo31_fast_1080": 0.10,
    "hailuo23_1080": 0.082,
    "veo31_lite": 0.03,
    "image": 0.05,
    "voice_per_1k_chars": 0.08,
    "mock": 0.0,
}

# fal.ai queue endpoints (UNVERIFIED model paths; set after Day 10 bake-off)
FAL_QUEUE = "https://queue.fal.run"
FAL_MODELS = {
    "kling30_std": os.environ.get("FAL_MODEL_KLING", "fal-ai/kling-video/v3/standard/text-to-video"),
    "veo31_fast_1080": os.environ.get("FAL_MODEL_VEO_FAST", "fal-ai/veo3.1/fast"),
    "hailuo23_1080": os.environ.get("FAL_MODEL_HAILUO", "fal-ai/minimax/hailuo-2.3/standard/text-to-video"),
    "image": os.environ.get("FAL_MODEL_IMAGE", "fal-ai/nano-banana"),
}

ELEVEN_TTS_URL = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128"
ELEVEN_MODEL = os.environ.get("ELEVEN_MODEL", "eleven_multilingual_v2")


def secret(name: str) -> str:
    """Read a key from the environment only. Keys never live in the repo (governance Section 10)."""
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"{name} is not set. Install it in the Mac Mini keychain/env (Day 4); never commit it.")
    return value
