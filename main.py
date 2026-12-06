#!/usr/bin/env python3
"""Last Slice, One Line.

Writes one first-person line from the abandoned final pizza slice to
entry.txt. The competition gate accepts UTF-8 text containing 1 to 140
characters and rejects whitespace-only output, so this program checks
the fixed line before writing it without a trailing newline.

Only Python's standard library is used, and no network access occurs.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path


LINE = (
    "Everyone said, 'No, you take the last slice'; now I'm alone "
    "in this box with a grease stain shaped like Australia."
)

MIN_CHARS = 1
MAX_CHARS = 140

# These fragments keep the joke anchored to the brief: a named last
# slice, a speaker left behind, the box, and one concrete visual detail.
REQUIRED_FRAGMENTS = (
    "last slice",
    "I'm alone",
    "this box",
    "grease stain",
)


class EntryError(ValueError):
    """Raised when the fixed line fails a validation check."""


def validate(line: str) -> bytes:
    """Validate the line and return its exact UTF-8 encoding."""
    if not line.strip():
        raise EntryError("entry must not be only white space")
    if line != line.strip():
        raise EntryError("entry must not have surrounding white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise EntryError(
            f"entry has {len(line)} characters; expected "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if "\n" in line or "\r" in line or "\t" in line:
        raise EntryError("entry must occupy exactly one line without tabs")
    if "  " in line:
        raise EntryError("entry must not contain a double space")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise EntryError("entry must not contain control characters")

    # The brief asks for one line; keeping it to one sentence as well
    # preserves the setup-and-punchline shape. The semicolon is the
    # hinge between everybody's politeness and the slice's fate.
    if not line.endswith("."):
        raise EntryError("entry must end with a full stop")
    if any(char in line[:-1] for char in ".!?"):
        raise EntryError("entry must be a single sentence")
    if line.count(";") != 1:
        raise EntryError("entry must contain exactly one semicolon")
    if "'No, you take the last slice'" not in line:
        raise EntryError("entry is missing the quoted politeness line")

    lowered = line.lower()
    missing = [
        fragment
        for fragment in REQUIRED_FRAGMENTS
        if fragment.lower() not in lowered
    ]
    if missing:
        raise EntryError(f"entry is missing required detail: {missing!r}")

    try:
        return line.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise EntryError(f"entry is not valid UTF-8 text: {exc}") from exc


def resolve_output_path() -> Path:
    """Resolve entry.txt from the runner environment or local defaults.

    MAKEFUN_OUTPUT_DIR names a directory. MAKEFUN_OUTPUT may name either
    a directory or the destination file. Without either variable, an
    existing /output directory wins; otherwise ./output is used.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir).expanduser() / "entry.txt"

    output = os.environ.get("MAKEFUN_OUTPUT", "").strip()
    if output:
        candidate = Path(output).expanduser()
        if candidate.is_dir() or output.endswith(("/", os.sep)):
            return candidate / "entry.txt"
        return candidate

    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "output" / "entry.txt"


def write_and_verify(path: Path, expected: bytes) -> None:
    """Atomically write the encoded line and verify the bytes read back.

    The entry first lands in a sibling temporary file. Replacing the
    destination only after the temporary file has been flushed means a
    reader cannot observe a partially written entry, and a failed write
    leaves any previous destination untouched.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.tmp")
    try:
        with temporary.open("wb") as handle:
            handle.write(expected)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise

    actual = path.read_bytes()
    if actual != expected:
        raise EntryError(
            f"read-back mismatch for {path}: wrote {len(expected)} bytes, "
            f"read {len(actual)} bytes"
        )
    if actual.decode("utf-8", errors="strict") != LINE:
        raise EntryError(f"read-back text mismatch for {path}")


def main() -> int:
    """Validate, write, verify, and report the entry."""
    try:
        encoded = validate(LINE)
        destination = resolve_output_path()
        write_and_verify(destination, encoded)
    except (EntryError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {destination} ({len(LINE)} chars, {len(encoded)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
