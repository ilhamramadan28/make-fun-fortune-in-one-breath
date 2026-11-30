"""Fortune in One Breath — one-sentence fortune for a person living in 2026.

The entry is a single fortune-cookie line: wise, memorable, speaking to
a life of screens, speed and uncertainty, and generous rather than a
scolding. It is written verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

FORTUNE = "Your attention is the rarest currency; spend it on what loves you back."


def main() -> None:
    # The house gate requires 1 to 80 characters of non-blank UTF-8 text.
    text = FORTUNE.strip()
    if not 1 <= len(text) <= 80:
        raise ValueError(f"fortune must be 1-80 chars, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
