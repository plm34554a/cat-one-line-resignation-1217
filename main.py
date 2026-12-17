"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line (at most 25 words) from a house
cat to its human, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "Dear Management, I resign: 'pspsps' is not a management strategy, "
    "and the red dot I chased for nine years was never a promotion."
)


def main() -> None:
    # Gate: one line, at most 25 words, 1-200 characters of UTF-8 text.
    assert "\n" not in LINE
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) + 1 <= 200

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
