"""The Fridge Texts at 3AM - one-line entry for make.fun.

Writes the single text a fridge would send its owner at 3am to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
Deterministic, standard library only.
"""

import os

LINE = (
    "we need to talk about the chicken. it's day six. "
    "i've kept its secret this long, but even i have limits."
)


def main() -> None:
    # Gate: entry must be 1-160 characters and not only whitespace.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
