#!/usr/bin/env python3
"""Write one short text to a boss after waking up two hours late."""
import os
from pathlib import Path

MESSAGE = (
    "Sorry boss, my alarm clock unionized overnight and demanded weekends, "
    "back pay, and my immediate surrender. I'm en route now, coffee in hand."
)


def validate(message: str) -> None:
    words = message.split()
    assert message.strip(), "message must not be empty"
    assert "\n" not in message, "must be one text message"
    assert len(words) < 25, f"message is {len(words)} words, must be under 25"
    assert "boss" in message.lower(), "message must address the boss"
    assert "en route" in message.lower(), "message should say help is on its way"


def main() -> None:
    validate(MESSAGE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")
    print(f"{len(MESSAGE.split())} words: {MESSAGE}")


if __name__ == "__main__":
    main()
