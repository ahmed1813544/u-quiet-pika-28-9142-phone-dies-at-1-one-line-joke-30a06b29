"""One-line joke entry: the phone that dies at 1%."""

import os


def joke() -> str:
    return (
        "At 1%, my phone lasts three hours in my pocket, but open Maps "
        "and it dies like I just asked it to run a marathon."
    )


def main() -> None:
    line = joke()
    # The gate allows 1 to 140 characters on a single line.
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
