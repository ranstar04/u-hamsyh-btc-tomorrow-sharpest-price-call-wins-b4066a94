"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one coherent thesis, two sentences) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, no network.
"""

import os

CALL = (
    "BTC pushes higher tomorrow toward $50,000 as the Anthropic-OpenAI "
    "reassurance keeps unwinding last week's post-quantum panic sell-off. "
    "The call dies on a daily close below $45,000."
)


def main():
    # Gate check, mirroring the bounty gate: 1-400 chars, not blank.
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"entry length {len(text)} out of gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
