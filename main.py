"""Write one line: the bed's excuse for not letting its owner get up."""

import os

LINE = (
    "Sorry, no — you rolled onto my cold side at 3 a.m., and the warm "
    "side you abandoned is telling the pillow you cheated."
)


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
