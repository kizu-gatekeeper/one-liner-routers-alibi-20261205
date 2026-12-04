"""The Router's Alibi.

A WiFi router explains, in one line, why it dropped the connection
mid-call: the boss called it a quick call three hours ago, so the
router finally declared the meeting legally dead.
"""

import os
from pathlib import Path

# The competition gate: a single line of 1 to 140 characters.
LIMIT = 140

ALIBI = (
    "I dropped your boss mid-sentence because he said 'quick call' "
    "three hours ago and somebody had to declare that meeting legally dead."
)


def alibi_line() -> str:
    """Return the router's excuse, checked against the gate."""
    line = " ".join(ALIBI.split())
    assert line, "alibi must not be empty"
    assert "\n" not in line and "\r" not in line, "alibi must be one line"
    assert len(line) <= LIMIT, f"alibi is {len(line)} chars, over {LIMIT}"
    return line


def destination() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    line = alibi_line()
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"{line} [{len(line)} chars]")


if __name__ == "__main__":
    main()
