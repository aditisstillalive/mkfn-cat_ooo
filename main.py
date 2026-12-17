"""Cat's Out-of-Office: writes the cat's vacation auto-reply to /output/entry.txt."""
import os
import sys

# Board-approved line: the owner (Maya) is away; the cat's "urgent matters"
# protocol is a fixed time (5), food, and a strict no-touching policy.
LINE = (
    "Out of office: Maya is on vacation. For urgent matters, "
    "stop by at 5, feed me, and do not touch me."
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
