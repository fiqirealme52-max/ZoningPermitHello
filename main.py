"""Write the one-line excuse to the entry output file."""

from pathlib import Path

EXCUSE = (
    "Blame the city: my printing permit required 387 lines of zoning, "
    "12 of parking, and 1 that actually prints hello world."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
