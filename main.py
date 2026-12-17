"""Self-Incriminating Bug Lines: The Long Comedy Jam entry.

Writes exactly one funny bug-report subject line to entry.txt in the
output directory. The reporter in the line is unmistakably the one at
fault: he joined a dating app to check on his wife, and the app
matched him with his wife.
"""

import os
import sys

# The one subject line this entry submits. It is deliberately short
# enough to read in a single breath, and the turn lands on the last
# few words: the person he was checking on is the person he matched.
ENTRY_LINE = (
    "BUG: I joined a dating app to check if my wife was on it, "
    "and it matched me with my wife"
)

# Gate from the competition rules: UTF-8 text of 1 to 200 characters,
# not only white space, in /output/entry.txt.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not isinstance(line, str):
        raise TypeError("entry line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS} to {MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    # The gate reads the file as UTF-8, so prove it encodes cleanly.
    line.encode("utf-8")
    return line


def output_path() -> str:
    """Resolve where entry.txt goes, never inside the repository."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def main() -> int:
    line = validate(ENTRY_LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write the exact line with no trailing newline, so the judged
    # text is byte-for-byte the subject line above.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
