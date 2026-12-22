"""Appointments you never made.

Remake entry: the mosquito is not a hunter, it is a calendar
event. It arrives at 3:00 a.m. sharp -- punctual, not random --
rises from under the bed, and keeps its standing appointment
with your left ankle. The sleeper never booked any of this;
the mosquito booked it for them, and it never cancels.

The brief's three coordinates (time, room place, body part)
are separate beats, each checked present before the single
line is allowed out, and the line must fit 100 characters.
"""

import os
import sys

LIMIT = 100

# The three coordinates the brief demands, plus the punchline.
BEATS = (
    "3:00 a.m. sharp",           # time: punctual, to the minute
    "your left ankle",           # body part: the appointment site
    "from under the bed",        # room place: where it waited
    "I keep appointments you never made.",  # punchline
)


def build_line() -> str:
    """Join the beats: time, ankle, hiding place, then the claim."""
    time, ankle, hiding, claim = BEATS
    return f"{time}, {ankle}, {hiding}: {claim}"


def validate(text: str) -> str:
    """Gate the line: one line, <=100 chars, every beat present."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for beat in BEATS:
        if beat not in text:
            raise ValueError(f"missing beat: {beat}")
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
