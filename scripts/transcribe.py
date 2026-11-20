# /// script
# requires-python = ">=3.9"
# dependencies = ["faster-whisper>=1.0", "av<19"]
# ///
# PyAV 19 removed an argument that faster-whisper 1.2.1 passes; the fix is merged but not yet released.
# https://github.com/SYSTRAN/faster-whisper/issues/1589
"""Transcribe a recording on your own computer with faster-whisper.

Writes two files next to the recording (or into --out-dir):
  NAME.words.tsv  one line per word: start seconds, end seconds, word
  NAME.srt        captions for the whole recording

The words file is what clip_plan.py reads to choose clean start and end points.
The model downloads once on the first run (the "small" model is about 480 MB).
"""

from __future__ import annotations

import argparse
from pathlib import Path

from faster_whisper import WhisperModel


def stamp(seconds: float) -> str:
    ms = max(0, round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def caption_groups(words: list[tuple[float, float, str]], per_line: int, pause: float) -> list[list[tuple[float, float, str]]]:
    """Groups words into short caption lines. A line ends at a full stop, at a pause or at per_line words."""
    groups: list[list[tuple[float, float, str]]] = []
    line: list[tuple[float, float, str]] = []
    for i, word in enumerate(words):
        line.append(word)
        nxt = words[i + 1] if i + 1 < len(words) else None
        ends_sentence = word[2].rstrip().endswith((".", "?", "!"))
        paused = nxt is not None and nxt[0] - word[1] >= pause
        if len(line) >= per_line or ends_sentence or paused or nxt is None:
            groups.append(line)
            line = []
    return groups


def write_srt(groups: list[list[tuple[float, float, str]]], path: Path) -> None:
    blocks = []
    for n, line in enumerate(groups, start=1):
        text = " ".join(w[2].strip() for w in line)
        blocks.append(f"{n}\n{stamp(line[0][0])} --> {stamp(line[-1][1])}\n{text}\n")
    path.write_text("\n".join(blocks), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Transcribe a recording to word timings and captions.")
    parser.add_argument("media", type=Path, help="video or audio file")
    parser.add_argument("--model", default="small", help="tiny, base, small, medium, large-v3 (default: small)")
    parser.add_argument("--language", default=None, help="language code such as en; detected when left out")
    parser.add_argument("--words-per-line", type=int, default=4, help="most words in one caption line (default: 4)")
    parser.add_argument("--out-dir", type=Path, default=None, help="folder for the output files")
    args = parser.parse_args()

    out_dir = args.out_dir or args.media.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = args.media.stem

    # int8 runs on any CPU. On an NVIDIA GPU, change device to "cuda" and compute_type to "float16".
    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(args.media), language=args.language, word_timestamps=True)

    words = [(w.start, w.end, w.word) for segment in segments for w in (segment.words or [])]
    if not words:
        raise SystemExit("No speech found.")

    tsv = out_dir / f"{stem}.words.tsv"
    tsv.write_text("".join(f"{s:.3f}\t{e:.3f}\t{t.strip()}\n" for s, e, t in words), encoding="utf-8")
    srt = out_dir / f"{stem}.srt"
    write_srt(caption_groups(words, args.words_per_line, pause=0.5), srt)

    print(f"language {info.language}, {len(words)} words, speech ends at {words[-1][1]:.2f} s")
    print(f"wrote {tsv} and {srt}")


if __name__ == "__main__":
    main()
