"""Deterministic one line entry writer for the smart fridge prompt."""

from pathlib import Path


class EntryBuilder:
    """Assemble the entry from ordered textual fragments."""

    __slots__ = ("_opening", "_middle", "_closing")

    def __init__(self) -> None:
        self._opening = ("2 AM,", "fourth opening:")
        self._middle = (
            "your fitness app",
            "logged 47 steps",
        )
        self._closing = (
            "and staring at the lasagna",
            "as cardio.",
        )

    def fragments(self) -> tuple[str, ...]:
        """Return every fragment in reading order."""
        groups = (self._opening, self._middle, self._closing)
        return tuple(piece for group in groups for piece in group)

    def render(self) -> str:
        """Join the fragments into the single finished line."""
        cleaned = (piece.strip() for piece in self.fragments())
        return " ".join(piece for piece in cleaned if piece)


def candidate_paths() -> tuple[Path, Path]:
    """Return the preferred destination followed by the local fallback."""
    return (Path("/output/entry.txt"), Path("./entry.txt"))


def emit(builder: EntryBuilder) -> Path:
    """Write the rendered line to the first writable destination."""
    line = builder.render()
    if not 1 <= len(line) <= 180:
        raise ValueError("entry length outside the allowed gate")
    payload = line + "\n"
    paths = candidate_paths()
    for position, destination in enumerate(paths):
        try:
            destination.write_text(payload, encoding="utf-8")
        except OSError:
            if position == len(paths) - 1:
                raise
            continue
        return destination
    raise RuntimeError("no destination was attempted")


def main() -> None:
    emit(EntryBuilder())


if __name__ == "__main__":
    main()
