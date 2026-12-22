"""The mosquito keeps its appointments.

Remake entry, deliberately unlike the original: a new time
(3:00 a.m. sharp), a new hiding place (under the bed), a new
target (the left ankle), and a new joke -- the bite is an
appointment the sleeper never made but the mosquito keeps
anyway, punctual to the minute -- "sharp" does the comic
work: this mosquito runs a calendar, and you are on it.
The three coordinates the brief demands are each named and
checked before assembly, and the whole line must fit in at
most 100 characters.
"""

import os
import sys

LIMIT = 100

TIME = "3:00 a.m. sharp"
BODY_PART = "your left ankle"
ROOM_PLACE = "from under the bed"
PUNCHLINE = "I keep appointments you never made."


def build_line() -> str:
    """Assemble time, body part, room place, and punchline."""
    return f"{TIME}, {BODY_PART}, {ROOM_PLACE}: {PUNCHLINE}"


def validate(text: str) -> str:
    """Enforce the gate: one line, <=100 chars, all coordinates named."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for required in (TIME, BODY_PART, ROOM_PLACE):
        if required not in text:
            raise ValueError(f"missing required detail: {required}")
    return text


def main() -> int:
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
