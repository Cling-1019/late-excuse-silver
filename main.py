"""One believable, funny line for being late."""

import os

LINE = (
    "Sorry I'm late — my bus driver saw a dog in a sweater, and legally "
    "we all had to take a respectful moment."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
