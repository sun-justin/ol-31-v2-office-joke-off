"""One-sentence office joke entry.

Writes a single original office-life joke to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only.
"""

import os

JOKE = "I told HR I was burned out, so they booked a 6am Saturday meeting to help me relax."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
