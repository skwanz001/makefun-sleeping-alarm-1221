"""Funniest Excuse for Sleeping Through Your Alarm — make.fun entry.

Writes exactly one short line (1-140 characters) to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Sorry, in my dream I'd already showered and commuted to work, "
    "so when the alarm rang I took it as my lunch break."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS or "\n" in line:
        raise ValueError("entry must be one line of 1-%d characters" % MAX_CHARS)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character in the file.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
