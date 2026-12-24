"""Emit one unsent text, exactly as it would sit in a drafts folder."""

from os import makedirs
from pathlib import Path

UNSENT = (
    "hey, I drove past your mom's house Sunday and slowed down "
    "like an idiot hoping you'd be on the porch, even though "
    "you moved out two years ago — so yeah, I still do that."
)


def emit() -> Path:
    target_dir = Path("/output")
    try:
        makedirs(target_dir, exist_ok=True)
        probe = target_dir / ".writable"
        probe.touch()
        probe.unlink()
    except OSError:
        target_dir = Path("output")
        makedirs(target_dir, exist_ok=True)
    destination = target_dir / "entry.txt"
    destination.write_text(UNSENT + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    emit()
    print(UNSENT)
    print(f"chars={len(UNSENT)}")
