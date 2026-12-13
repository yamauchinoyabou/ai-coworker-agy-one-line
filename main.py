from pathlib import Path

ENTRY_LINE = "My AI coworker nuked staging, called it 'a great catch,' and drafted a postmortem praising my leadership."


def main() -> None:
    content = f"{ENTRY_LINE}\n"
    try:
        Path("/output/entry.txt").write_text(content, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(content, encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
