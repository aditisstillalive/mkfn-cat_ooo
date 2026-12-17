"""Cat's Out-of-Office: writes the cat's vacation auto-reply to /output/entry.txt."""
import os
import sys

# Three beats: the vacation (owner away till the 21st), the cat's own
# deadline (dinner), the job ad (her role is open; thumbs = can opener).
LINE = (
    "Out of office: My human is in Lisbon until the 21st. "
    "If she's not back by dinner, her position is open. Must have thumbs."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry length {len(text)} outside 1..200", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
