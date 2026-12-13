"""AI coworker contest entry generator."""
from pathlib import Path

ENTRY_LINE = "My AI coworker incinerated 50k tokens fixing a typo, broke prod, and still asked for a performance review."


def main() -> None:
    content = f"{ENTRY_LINE}\n"
    try:
        Path("/output/entry.txt").write_text(content, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(content, encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
