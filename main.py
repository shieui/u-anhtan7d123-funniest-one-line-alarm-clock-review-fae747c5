"""One-line alarm clock review, capped at 140 characters.

The joke: 6:30 was aspirational when I set it, but the clock treats
the setting as binding, and every snooze press reads like a signature
ratifying a deal I never meant to sign. Star rating up front keeps it
unmistakably a review; the contract metaphor carries the punchline.
"""

import os
import sys

LIMIT = 140
LINE = (
    "★☆☆☆☆ I set 6:30 as a motivational poster; it took it as a "
    "contract, screams on time, and treats snooze as my signature."
)
MUST_HAVE = ("★", "6:30", "contract", "snooze")


def checked_line() -> str:
    line = LINE.strip()
    if not line or "\n" in line:
        raise SystemExit("review must be exactly one non-empty line")
    if len(line) > LIMIT:
        raise SystemExit(f"review runs {len(line)} chars, limit {LIMIT}")
    missing = [token for token in MUST_HAVE if token not in line]
    if missing:
        raise SystemExit(f"review dropped required beats: {missing}")
    return line


def destination() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "ENTRY_OUTPUT_DIR"
    )
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def emit(line: str) -> None:
    path = destination()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = path + ".part"
    with open(tmp, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != line + "\n":
            raise SystemExit("read-back mismatch after write")


if __name__ == "__main__":
    emit(checked_line())
    sys.exit(0)
