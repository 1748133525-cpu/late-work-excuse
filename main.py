from pathlib import Path

EXCUSE = "My alarm clock filed for PTO, so my cat woke me by sitting on my face at 9:03."

def validate(excuse: str) -> str:
    """Return the excuse unchanged, or fail if it breaks the entry rules."""
    assert excuse == excuse.strip(), "Excuse must not have surrounding whitespace"
    assert 1 <= len(excuse) <= 140, "Excuse must be 1-140 characters"
    assert "\n" not in excuse and "\r" not in excuse, "Excuse must be a single line"
    return excuse


def main() -> None:
    excuse = validate(EXCUSE)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(excuse + "\n", encoding="utf-8")

    # Verify what landed on disk, not just what was meant to be written.
    written = output_path.read_text(encoding="utf-8")
    assert written == excuse + "\n", "Written entry does not match the excuse"
    assert len(written.rstrip("\n").splitlines()) == 1, "Entry must be one line"

    print(excuse)


if __name__ == "__main__":
    main()
