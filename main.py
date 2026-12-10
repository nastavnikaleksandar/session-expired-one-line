from pathlib import Path


LINE = (
    "Your session has expired; please log in again. "
    "Your unsaved work is safe in the one place you can't reopen: before."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
