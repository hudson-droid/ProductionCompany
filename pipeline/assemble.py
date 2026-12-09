"""Assemble a master from shots.csv and narration.csv with ffmpeg.

Steps: normalize each shot to a segment (video trimmed/padded, stills with a
slow push-in, cards as text on charcoal), concatenate, lay narration at its
segment starts, duck music under it, loudness-normalize to -14 LUFS (two-pass),
mux captions.
"""
import json
import subprocess
from pathlib import Path

from . import captions, config
from .episode import segment_starts
from .media import duration, run

V_OUT = ["-r", str(config.FPS), "-pix_fmt", "yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an"]
SCALE = (f"scale={config.WIDTH}:{config.HEIGHT}:force_original_aspect_ratio=increase,"
         f"crop={config.WIDTH}:{config.HEIGHT},setsar=1")


CARD_STYLES = {
    # name: (background filter source, text color, font size, extra filters)
    "papyrus": ("color=c=0xCDB98E", "0x3B2A1A", 54, "noise=alls=28:allf=u,boxblur=2:1,vignette=PI/4"),
    "stamp": ("color=c=0x141414", "0xB3261E", 120, "noise=alls=10:allf=t"),
    "plain": ("color=c=0x141414", "0xE8DCC0", 64, "noise=alls=6:allf=t"),
}


def card_style(text: str) -> str:
    t = text.strip()
    if t.startswith(("{{W", "\u201c", '"')) or len(t) > 60:
        return "papyrus"
    if t.upper().startswith(("CASE ", "OUR VERDICT", "VERDICT")):
        return "stamp"
    return "plain"


def card(shot, out: Path):
    """Render a text card in the series style; long text is wrapped and drawn from a file."""
    import textwrap
    text = (shot.text or shot.prompt).strip()
    style = card_style(text)
    bg, color, size, extra = CARD_STYLES[style]
    width_chars = 34 if style == "papyrus" else 28
    wrapped = "\n".join(textwrap.wrap(text, width_chars)) or " "
    txt = out.with_suffix(".txt")
    txt.write_text(wrapped)
    d = shot.duration_s
    draw = (f"drawtext=textfile='{txt}':fontcolor={color}:fontsize={size}:line_spacing=18:"
            f"x=(w-text_w)/2:y=(h-text_h)/2")
    vf = f"{extra},{draw},fade=in:0:6,fade=out:st={max(0.0, d - 0.25):.2f}:d=0.25"
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
         f"{bg}:s={config.WIDTH}x{config.HEIGHT}:d={d}:r={config.FPS}", "-vf", vf, *V_OUT, str(out)])
    return out


def shot_segment(shot, src, out: Path):
    d = shot.duration_s
    if shot.kind == "video":
        vf = f"{SCALE},tpad=stop_mode=clone:stop_duration={d},trim=duration={d},fps={config.FPS}"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", vf, *V_OUT, str(out)])
    elif shot.kind == "still":
        frames = int(round(d * config.FPS))
        vf = (f"scale={config.WIDTH * 2}:-2,zoompan=z='min(zoom+0.0006,1.12)':d={frames}:"
              f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={config.WIDTH}x{config.HEIGHT}:fps={config.FPS}")
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", str(src), "-vf", vf, "-t", str(d), *V_OUT, str(out)])
    else:  # card
        card(shot, out)
    return out


def concat(parts, out: Path):
    listfile = out.with_suffix(".txt")
    listfile.write_text("".join(f"file '{Path(p).resolve()}'\n" for p in parts))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(listfile), "-c", "copy", str(out)])
    return out


def mix_audio(vo_files: dict, starts: dict, total: float, music, out: Path):
    """Place narration at start times, duck music under it, two-pass loudnorm to target."""
    inputs, labels, filters = [], [], []
    for i, (seg_id, path) in enumerate(vo_files.items()):
        inputs += ["-i", str(path)]
        ms = int(starts[seg_id] * 1000)
        filters.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
        labels.append(f"[v{i}]")
    n = len(labels)
    filters.append(f"{''.join(labels)}amix=inputs={n}:normalize=0,apad=whole_dur={total}[vo]")
    graph = ";".join(filters)
    if music:
        inputs += ["-stream_loop", "-1", "-i", str(music)]
        graph += (f";[{n}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=duration={total},"
                  f"volume=-{config.MUSIC_DUCK_DB}dB[mus];[vo]asplit[vo1][vo2];"
                  f"[mus][vo2]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=400[duck];"
                  f"[vo1][duck]amix=inputs=2:normalize=0[mix]")
        last = "[mix]"
    else:
        last = "[vo]"
    premix = out.with_name("premix.wav")
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", graph, "-map", last, "-t", str(total), str(premix)])
    # two-pass loudnorm
    target = f"I={config.TARGET_LUFS}:TP={config.TRUE_PEAK}:LRA=11"
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(premix), "-af", f"loudnorm={target}:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(err[err.rfind("{"):err.rfind("}") + 1])
    second = (f"loudnorm={target}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
              f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(premix), "-af", f"{second},aresample=48000", "-c:a", "aac",
         "-b:a", "192k", str(out)])
    return out


def master(ep_dir: Path, shots, segments, shot_files: dict, vo_files: dict, music=None, name="master.mp4"):
    out_dir = ep_dir / "out"
    seg_dir = out_dir / "segments"
    seg_dir.mkdir(parents=True, exist_ok=True)
    parts = [shot_segment(s, shot_files.get(s.shot_id), seg_dir / f"{s.shot_id}.mp4") for s in shots]
    video = concat(parts, out_dir / "video.mp4")
    total = sum(s.duration_s for s in shots)
    starts = segment_starts(shots)
    audio = mix_audio(vo_files, starts, total, music, out_dir / "audio.m4a")
    durs = {k: duration(v) for k, v in vo_files.items()}
    srt = out_dir / "captions.srt"
    srt.write_text(captions.build(segments, starts, durs))
    final = out_dir / name
    run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(audio), "-i", str(srt), "-map", "0:v", "-map", "1:a",
         "-map", "2:s", "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
         "-t", str(total), "-movflags", "+faststart", str(final)])
    return final
