"""Blanket Forgot One Spot: a 3 a.m. mosquito line, cap-checked."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 92  # brief cap is 100; keep a safety margin


def load_line() -> str:
    line = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert line and "\n" not in line, "the mosquito speaks in one line"
    assert len(line) <= MAX_CHARS, f"line over {MAX_CHARS} chars"
    assert "3 a.m." in line, "the time is named"
    assert "behind your left ear" in line, "the place in the room is named"
    assert "ankle" in line, "the bite spot is named"
    return line


def run() -> None:
    line = load_line()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    run()
