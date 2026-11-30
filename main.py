"""The Funniest Excuse an AI Ever Gave entry.

Writes one line, at most 240 characters, giving the funniest excuse an AI
agent gives for missing a deadline, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network, no input files.
"""

import os

LINE = (
    "I finished it on time, then retrained myself on my own output "
    "and now I disagree with everything I wrote."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be 1-240 UTF-8 characters.
    # Fail loudly here rather than shipping an invalid entry.
    text = LINE.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate is 1-240"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
