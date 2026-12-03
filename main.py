"""Write the navigation device's final line to /output/entry.txt."""

from pathlib import Path


LINE = (
    "In 300 meters, turn left. I won't be coming with you. "
    "You never listen anyway."
)


def main() -> None:
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"

    payload = LINE + "\n"
    assert 1 <= len(payload) <= 200, "entry must be 1-200 characters total"

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
