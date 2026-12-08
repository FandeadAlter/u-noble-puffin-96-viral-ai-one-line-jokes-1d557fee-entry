"""Write one original one-line joke to /output/entry.txt."""

import os

JOKE = "I don't procrastinate; I give every deadline the space it needs to become an emergency."


def validate_joke(text: str) -> str:
    """Return text unchanged if it is a valid one-line entry.

    Explicit checks (not assert, which python -O strips) so an invalid
    joke can never be written: it must be non-empty, a single line with
    no leading/trailing whitespace, and at most 280 characters.
    """
    if not text or text != text.strip():
        raise ValueError("joke must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be exactly one line")
    if len(text) > 280:
        raise ValueError(f"joke is {len(text)} characters, over the 280 limit")
    return text


def verify_output(path: str, expected: str) -> None:
    """Re-read the written file and confirm it holds exactly one line."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    if lines != [expected]:
        raise ValueError(f"{path} does not contain exactly the expected one line")


def main() -> None:
    joke = validate_joke(JOKE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(joke + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(joke + "\n")
    verify_output(path, joke)
    print(joke)
    print(f"{len(joke)} characters -> {path}")


if __name__ == "__main__":
    main()
