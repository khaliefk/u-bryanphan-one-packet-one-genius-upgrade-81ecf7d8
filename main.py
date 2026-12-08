ENTRY = "Swirl a spoonful of mayu, garlic slow-fried in oil to mahogany-black, through steaming instant noodles so their thin broth turns dark, smoky-sweet and glossy on springy strands."


def validate(entry: str) -> None:
    """Fail fast when the entry breaks the one-sentence length gate."""
    assert 1 <= len(entry) <= 180, f"entry length {len(entry)} outside 1..180 characters"
    assert entry.strip(), "entry must contain visible text, not only whitespace"
    assert entry == entry.strip(), "entry must not carry leading or trailing whitespace"


def write_entry(entry: str) -> None:
    """Write the entry to /output/entry.txt, falling back to ./entry.txt."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(entry)


def main() -> None:
    """Validate the entry, then write it out byte for byte."""
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
