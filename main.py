"""Self-Incriminating Bug Lines: The Long Comedy Jam entry.

Writes exactly one funny bug-report subject line to entry.txt in the
output directory. The reporter in the line is unmistakably the one at
fault: he joined a dating app to check on his wife, and the app
matched him with his wife.
"""

import os
import sys
import unicodedata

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
    # Reject anything a plain-text judge could misread or hide: control
    # characters (incl. tab/DEL), format characters such as zero-width
    # joiners and the BOM, surrogates, and private-use code points.
    # The only whitespace allowed inside the line is a single ASCII
    # space, so the rendered subject can never differ from the bytes.
    for char in line:
        if char == " ":
            continue
        if char.isspace():
            raise ValueError(
                f"entry must use plain spaces only, got U+{ord(char):04X}"
            )
        if unicodedata.category(char) in ("Cc", "Cf", "Cs", "Co"):
            raise ValueError(
                f"entry contains a non-printing character U+{ord(char):04X}"
            )
    if "  " in line:
        raise ValueError("entry must not contain consecutive spaces")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS} to {MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    # The gate reads the file as UTF-8, so prove it encodes cleanly
    # and round-trips back to exactly the same text (no BOM, no
    # lossy substitution).
    encoded = line.encode("utf-8", errors="strict")
    if encoded.decode("utf-8", errors="strict") != line:
        raise ValueError("entry does not round-trip through UTF-8")
    if encoded.startswith(b"\xef\xbb\xbf"):
        raise ValueError("entry must not start with a UTF-8 BOM")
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
    # Read the file back as raw bytes and fail loudly if what landed
    # on disk is not byte-for-byte the validated line (e.g. a stray
    # trailing newline added by a future edit).
    with open(path, "rb") as handle:
        if handle.read() != line.encode("utf-8"):
            raise OSError(f"written entry at {path} does not match the line")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
