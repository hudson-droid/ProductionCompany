"""Generation providers. MockProvider needs no network or keys (tests, smoke).

Real providers call vendor APIs; their request shapes are UNVERIFIED until
the Day 13 run on the Mac Mini. Keys come from the environment only.
"""
import json
import time
import urllib.request
from pathlib import Path

from . import config
from .media import run

PALETTE = ["0x1c2b2b", "0x2b3a35", "0x3a2f22", "0x14201f", "0x40362a"]


class MockProvider:
    name = "mock"

    def video(self, prompt, seconds, out: Path, idx=0):
        color = PALETTE[idx % len(PALETTE)]
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
             f"color=c={color}:s={config.WIDTH}x{config.HEIGHT}:d={seconds}:r={config.FPS}",
             "-vf", "noise=alls=12:allf=t", "-pix_fmt", "yuv420p", str(out)])
        return 0.0

    def image(self, prompt, out: Path, idx=0):
        color = PALETTE[(idx + 2) % len(PALETTE)]
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
             f"color=c={color}:s={config.WIDTH}x{config.HEIGHT}:d=1", "-vf", "vignette", "-frames:v", "1", str(out)])
        return 0.0

    def tts(self, text, out: Path):
        seconds = max(1.0, len(text.split()) / 2.5)  # 150 wpm
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"sine=frequency=180:duration={seconds}",
             "-af", "volume=0.3,tremolo=f=4:d=0.6", "-ar", "44100", str(out)])
        return 0.0

    def music(self, seconds, out: Path):
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
             f"anoisesrc=color=brown:duration={seconds}:amplitude=0.3", "-af", "lowpass=f=400",
             "-ar", "44100", str(out)])
        return 0.0


def _http(url, payload=None, headers=None, method="POST"):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={"Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


class FalProvider:
    """fal.ai queue API (UNVERIFIED shapes: submit, poll status_url, fetch response_url)."""
    name = "fal"

    def __init__(self):
        self.key = config.secret("FAL_KEY")

    def _submit(self, model_key, args):
        headers = {"Authorization": f"Key {self.key}"}
        sub = json.loads(_http(f"{config.FAL_QUEUE}/{config.FAL_MODELS[model_key]}", args, headers))
        for _ in range(240):
            status = json.loads(_http(sub["status_url"], headers=headers, method="GET"))
            if status.get("status") == "COMPLETED":
                return json.loads(_http(sub["response_url"], headers=headers, method="GET"))
            time.sleep(5)
        raise TimeoutError(f"fal job {sub.get('request_id')} did not finish in 20 min")

    def video(self, prompt, seconds, out: Path, model="kling30_std", idx=0):
        result = self._submit(model, {"prompt": prompt, "duration": str(int(round(seconds))), "aspect_ratio": "16:9"})
        out.write_bytes(urllib.request.urlopen(result["video"]["url"], timeout=300).read())
        return config.PRICES[model] * seconds

    def image(self, prompt, out: Path, idx=0):
        result = self._submit("image", {"prompt": prompt, "aspect_ratio": "16:9"})
        out.write_bytes(urllib.request.urlopen(result["images"][0]["url"], timeout=120).read())
        return config.PRICES["image"]


class ElevenLabsProvider:
    name = "elevenlabs"

    def __init__(self):
        self.key = config.secret("ELEVENLABS_API_KEY")
        self.voice = config.secret("ELEVENLABS_VOICE_ID")

    def tts(self, text, out: Path):
        audio = _http(config.ELEVEN_TTS_URL.format(voice_id=self.voice),
                      {"text": text, "model_id": config.ELEVEN_MODEL}, {"xi-api-key": self.key})
        out.write_bytes(audio)
        return config.PRICES["voice_per_1k_chars"] * len(text) / 1000


def get(kind: str, mock: bool):
    if mock:
        return MockProvider()
    return {"video": FalProvider, "image": FalProvider, "tts": ElevenLabsProvider}[kind]()
