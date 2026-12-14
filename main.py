"""The funniest one-line excuse for being late (<=140 chars)."""
import os

LINE = "Running late — my keys were hiding in yesterday's coat, which was hiding from Monday too."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
