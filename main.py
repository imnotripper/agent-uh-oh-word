"""Emit the winning one-word entry for make.fun competition
u-danu-the-agent-s-uh-oh-4c0911e4 ("The Agent's Uh-Oh").

Writes the single word to /output/entry.txt, per the sealed scorer gate:
UTF-8 text, 1-99 characters, not only whitespace, exactly one word,
nothing attached. Standard library only.
"""

import os

LINE = "Buffering"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 99, f"word must be 1-99 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "word must be a single line"
    assert len(line.split()) == 1, "entry must be exactly one word"
    # Nothing attached: no punctuation or digits riding on the word.
    assert line.isalpha(), "entry must be a plain word, no punctuation"
    assert line.strip(), "word must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be byte-exactly the word.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == line, "round-trip mismatch in entry.txt"
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
