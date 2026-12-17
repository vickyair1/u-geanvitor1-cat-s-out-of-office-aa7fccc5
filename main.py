"""Cat's Out-of-Office entry.

Writes one short line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, for local runs).
"""

import os

LINE = (
    "Auto-reply from the cat: my human is on vacation, I have his chair "
    "and his inbox, and negotiations for a reply begin at one rotisserie "
    "chicken. No substitutions."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
