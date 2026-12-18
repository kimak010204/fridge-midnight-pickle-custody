"""One Line: The Fridge at Midnight.

Writes the entry line to entry.txt inside the output directory
the grader provides (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "I opened the fridge at midnight for water and somehow left "
    "negotiating custody of a pickle with a version of me who "
    "had already eaten the cheese."
)


def write_entry() -> str:
    """Write the one-liner where the grader reads it; return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
        fh.write("\n")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
