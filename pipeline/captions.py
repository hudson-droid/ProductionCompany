"""SRT captions from narration segments (timed by character share within a segment)."""
import textwrap


def ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def chunks(text: str, width=42, lines=2):
    wrapped = textwrap.wrap(text, width)
    return ["\n".join(wrapped[i:i + lines]) for i in range(0, len(wrapped), lines)]


def build(segments, starts: dict, durations: dict) -> str:
    """segments: list of Segment; starts/durations keyed by seg_id (seconds)."""
    out, n = [], 1
    for seg in segments:
        if seg.seg_id not in starts:
            continue
        parts = chunks(seg.text)
        total = sum(len(p) for p in parts) or 1
        t = starts[seg.seg_id]
        for p in parts:
            d = durations[seg.seg_id] * len(p) / total
            out.append(f"{n}\n{ts(t)} --> {ts(t + d)}\n{p}\n")
            n += 1
            t += d
    return "\n".join(out)
