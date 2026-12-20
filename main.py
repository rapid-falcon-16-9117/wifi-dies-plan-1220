#!/usr/bin/env python3
"""Write the one-sentence entry for the Wi-Fi backup plan competition."""
import os
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies, I plug in Grandma's 1978 radio, "
    "slow-dance with her for exactly one song, "
    "and pretend the static is applause."
)


def validate(entry: str) -> None:
    """Enforce the competition gate: one sentence, 1-240 characters."""
    if not 1 <= len(entry) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(entry)}")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "http" in entry or "@" in entry or "/" in entry:
        raise ValueError("entry must not contain links or account names")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
