"""One-Liner Laughs entry: writes a single funny sentence to entry.txt."""

import os

LINE = (
    "At 7:41 the gym named my towel Employee of the Month; "
    "it was the only one of us who showed up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
