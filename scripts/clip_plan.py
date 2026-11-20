"""Turn a rough start and end into clean cut points, and write the clip's captions.

You give it the words file from transcribe.py and the moment you want, roughly:

    python3 scripts/clip_plan.py episode.words.tsv 1:02 1:31 --srt clip.srt

It moves the start to just before the first word, so the clip does not open mid-word.
It moves the end forward to the next real pause, so the speaker finishes the sentence,
and it prints the words around the end so you can check. The captions it writes start
at zero, ready to burn into the cut clip.

Needs only Python 3.9 or later. No packages.
"""

from __future__ import annotations

import argparse
from pathlib import Path

Word = tuple[float, float, str]


def seconds(text: str) -> float:
    """Reads 75, 75.5, 1:15 or 0:01:15."""
    total = 0.0
    for part in text.split(":"):
        total = total * 60 + float(part)
    return total


def stamp(value: float) -> str:
    ms = max(0, round(value * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def read_words(path: Path) -> list[Word]:
    words: list[Word] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        start, end, text = line.split("\t", 2)
        words.append((float(start), float(end), text))
    return words


def plan(words: list[Word], start: float, end: float, pause: float, max_extra: float) -> tuple[float, float, int, int]:
    """Returns the clean start and end in seconds and the index of the first and last word kept."""
    first = next((i for i, w in enumerate(words) if w[1] > start), None)
    if first is None:
        raise SystemExit("No words after the start you gave.")
    lead = 0.15
    clean_start = words[first][0] - lead
    if first > 0:
        clean_start = max(clean_start, (words[first - 1][1] + words[first][0]) / 2)
    clean_start = max(0.0, clean_start)

    last = max((i for i, w in enumerate(words) if w[0] < end), default=first)
    last = max(last, first)
    # Keep going until the speaker pauses, but never more than max_extra seconds past the end you asked for.
    while last + 1 < len(words) and words[last + 1][0] - words[last][1] < pause and words[last + 1][1] <= end + max_extra:
        last += 1
    tail = 0.4
    clean_end = words[last][1] + tail
    if last + 1 < len(words):
        clean_end = min(clean_end, (words[last][1] + words[last + 1][0]) / 2)
    return clean_start, clean_end, first, last


def caption_lines(words: list[Word], per_line: int, pause: float) -> list[list[Word]]:
    lines: list[list[Word]] = []
    line: list[Word] = []
    for i, word in enumerate(words):
        line.append(word)
        nxt = words[i + 1] if i + 1 < len(words) else None
        if len(line) >= per_line or word[2].endswith((".", "?", "!")) or nxt is None or nxt[0] - word[1] >= pause:
            lines.append(line)
            line = []
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean cut points and captions for one clip.")
    parser.add_argument("words", type=Path, help="the .words.tsv file from transcribe.py")
    parser.add_argument("start", help="rough start, such as 62 or 1:02")
    parser.add_argument("end", help="rough end, such as 91 or 1:31")
    parser.add_argument("--srt", type=Path, help="write the clip's captions here")
    parser.add_argument("--pause", type=float, default=0.5, help="seconds of silence that count as a pause (default: 0.5)")
    parser.add_argument("--max-extra", type=float, default=10.0, help="most seconds to run past your end (default: 10)")
    parser.add_argument("--words-per-line", type=int, default=4, help="most words in one caption line (default: 4)")
    args = parser.parse_args()

    words = read_words(args.words)
    start, end, first, last = plan(words, seconds(args.start), seconds(args.end), args.pause, args.max_extra)

    before = " ".join(w[2] for w in words[max(first, last - 6) : last + 1])
    after = " ".join(w[2] for w in words[last + 1 : last + 6]) or "(end of recording)"
    gap = words[last + 1][0] - words[last][1] if last + 1 < len(words) else None
    print(f"start {start:.3f}")
    print(f"end   {end:.3f}")
    print(f"length {end - start:.2f} s")
    print(f"last words kept: ...{before}")
    print(f"next words cut:  {after}" + (f" (after a {gap:.2f} s pause)" if gap is not None else ""))

    if args.srt:
        kept = [(s - start, e - start, t) for s, e, t in words[first : last + 1]]
        blocks = []
        for n, line in enumerate(caption_lines(kept, args.words_per_line, args.pause), start=1):
            blocks.append(f"{n}\n{stamp(line[0][0])} --> {stamp(min(line[-1][1], end - start))}\n{' '.join(w[2] for w in line)}\n")
        args.srt.write_text("\n".join(blocks), encoding="utf-8")
        print(f"wrote {args.srt}")


if __name__ == "__main__":
    main()
