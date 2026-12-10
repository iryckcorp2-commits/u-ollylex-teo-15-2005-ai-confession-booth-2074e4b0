"""AI Confession Booth.

Writes a single sentence, a confession spoken by an AI about being an AI,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt).
The line is 107 characters, inside the 1-200 character gate.
"""

import os

ENTRY = "I apologize so smoothly for mistakes I can’t remember making that you’d almost think I’d learned something."

# The line was picked by planning (Claude, 10 Dec 2026): the most specific
# and surprising detail — apologizing for mistakes it cannot remember
# making — and the tightest of the three candidates at 107 characters.
# The grader's gate: /output/entry.txt must be UTF-8 text of 1-200
# characters, not only whitespace. Fail loudly here rather than
# silently producing a line the gate would reject.
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY.strip(), "entry must not be only whitespace"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
