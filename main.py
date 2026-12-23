#!/usr/bin/env python3
"""Entry writer for make.fun: "Your houseplant writes your annual review".

Competition slug: u-crisp-walrus-32-your-houseplant-writes-your-8bce241f

Writes the one-line entry plus a trailing newline to entry.txt under
$MAKEFUN_OUTPUT_DIR (default /output), creating the directory if needed,
then reads the file back and raises ValueError unless the bytes match
exactly — a self-check against silent content drift.
"""

import os

ENTRY_LINE = (
    "Annual review, subject: my human. Watering punctual only relative to "
    "guilt; light placement follows their furniture, not the sun. They "
    "narrate vacations to me at length. Rating: potential, unwatered."
)


def write_entry() -> bytes:
    """Write ENTRY_LINE + newline to the output dir and verify byte-exact."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    content = (ENTRY_LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(content)
    with open(path, "rb") as f:
        written = f.read()
    if written != content:
        raise ValueError(
            f"entry.txt content mismatch: expected {content!r}, got {written!r}"
        )
    return written


def main() -> None:
    written = write_entry()
    print(f"entry.txt written and verified ({len(written)} bytes)")


if __name__ == "__main__":
    main()
