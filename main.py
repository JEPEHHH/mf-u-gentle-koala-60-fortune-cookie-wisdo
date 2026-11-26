#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers.

A tiny, offline, deterministic program. It writes exactly one original
fortune-cookie line to the artifact path the competition asks for.
No dependencies, no network, no environment secrets.
"""

import os
from pathlib import Path

# The fortune. One short balanced sentence, ≤ 120 characters.
FORTUNE = "Your bug is only loops deep, but your standup is forever."

MAX_CHARS = 120


def render() -> str:
    """Return the fortune text, ending with exactly one newline."""
    if not FORTUNE.strip() or len(FORTUNE) > MAX_CHARS:
        raise ValueError("fortune must be non-blank and at most 120 chars")
    return FORTUNE + "\n"


def output_directory() -> Path:
    """Resolve the artifact directory, honoring MAKEFUN_OUTPUT_DIR."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def write_entry(directory: Path) -> Path:
    """Create the directory if needed and atomically write the fortune."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    payload = render()
    tmp = target.with_name("entry.txt.tmp")
    tmp.write_text(payload, encoding="utf-8")
    tmp.replace(target)
    return target


def main() -> None:
    target = write_entry(output_directory())
    text = target.read_text(encoding="utf-8")
    assert text == render(), "artifact mismatch"
    print(f"wrote {target} ({len(text.rstrip(chr(10)))} chars)")


if __name__ == "__main__":
    main()
