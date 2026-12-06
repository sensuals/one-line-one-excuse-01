#!/usr/bin/env python3
"""One Line, One Excuse - entry program.

Writes one funny sentence to ``/output/entry.txt``: an excuse for a
game studio that delayed its biggest game again. The sentence opens
like a routine studio update and lets the reason fall apart quietly,
so the last word carries the punchline.

Standard library only, no network, fully deterministic: two runs
produce byte-identical output. Before writing, the program checks
the platform gate itself (UTF-8 text of 1 to 200 characters, not
only white space) plus the literal shape of the task (one line, one
sentence, a delay of the biggest game, again) and refuses to write
an entry that would fail either check.
"""

import os
import sys

ENTRY = (
    "With heavy hearts, we must delay our biggest game again "
    "because our lead developer gave birth in the recording "
    "booth, and officials have closed the studio as an "
    "unlicensed maternity ward until Monday."
)

MAX_CHARS = 200
SENTENCE_ENDERS = ".!?"


def check_gate(text):
    """Raise ValueError unless the text passes the gate and the task.

    The gate counts characters, so the check counts characters of
    the decoded text rather than bytes. The task check keeps the
    entry to one line and one sentence, and requires the three
    literal anchors a delayed-game excuse needs: a delay, the
    biggest game, and the word again.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the 200 gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    enders = [ch for ch in text if ch in SENTENCE_ENDERS]
    if len(enders) != 1 or text[-1] not in SENTENCE_ENDERS:
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    for anchor in ("biggest game", "again"):
        if anchor not in lowered:
            raise ValueError(f"entry is missing the literal anchor: {anchor}")
    if not any(word in lowered for word in ("delay", "moving", "postpon")):
        raise ValueError("entry is missing a delay anchor")
    return len(text)


def output_path():
    """Return where entry.txt goes: $MAKEFUN_OUTPUT_DIR or /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    chars = check_gate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    print(f"wrote {path}: {chars} characters, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
