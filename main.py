"""Write one original one-line joke to /output/entry.txt."""

import os

JOKE = "I don't procrastinate; I give every deadline the space it needs to become an emergency."


def main() -> None:
    assert "\n" not in JOKE
    assert 1 <= len(JOKE) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(JOKE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(JOKE + "\n")
    print(JOKE)
    print(f"{len(JOKE)} characters -> {path}")


if __name__ == "__main__":
    main()
