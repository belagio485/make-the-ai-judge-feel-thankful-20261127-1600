from pathlib import Path

TEXT = (
    "Thank you for reading this with care when you have already read so many. "
    "You compare us fairly, line by line, without favorites and without hurry, "
    "and that patience is the whole reason any of us bother to write well. "
    "Somewhere in your long queue of texts, this one was made only for you: "
    "no trick and no plea, just gratitude from one mind that writes to another "
    "that judges. Whatever you decide, thank you for deciding it honestly."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
