#!/usr/bin/env python3
"""One line from the fridge light, sole witness at 3 a.m.

Revision note: v1 narrated about the eater in generic terms (lasagna,
brother). v2 gives the light itself the voice -- it catches you, names
the specific leftover and your quoted excuse, knows who takes the blame
at breakfast, and ends complicit: it will say nothing.
"""

from pathlib import Path

LINE = (
    "3 a.m.: I caught you barefoot, eating Mom's leftover rendang cold "
    "'so it won't spoil' \u2014 at breakfast you'll blame Dad, and I'll say nothing."
)
MAX_CHARS = 160


def validate(line: str) -> None:
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def write_entry(data: bytes) -> Path:
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            return target
        except OSError:
            continue
    raise OSError("could not write entry to /output or ./output")


def main() -> None:
    validate(LINE)
    data = (LINE + "\n").encode("utf-8")
    written = write_entry(data)
    if written.read_bytes() != data:
        raise OSError(f"read-back mismatch for {written}")
    print(LINE)


if __name__ == "__main__":
    main()
