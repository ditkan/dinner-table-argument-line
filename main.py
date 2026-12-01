"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to ``entry.txt`` (in ``$OUTPUT_DIR`` or ``/output`` by default).
"""

import os

LINE = "Peeling the skin off roast chicken should send you to the kids' table — the crispy part is the whole point of the bird."


def main() -> None:
    assert LINE, "entry line must not be empty"
    assert LINE == LINE.strip(), "entry must not start or end with whitespace"
    assert 1 <= len(LINE) <= 180, f"entry must be 1-180 characters, got {len(LINE)}"
    assert len(LINE.split()) <= 25, f"entry must be at most 25 words, got {len(LINE.split())}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.endswith(".") and LINE.count(".") == 1, "entry must be one sentence ending in a full stop"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == LINE, "round-trip mismatch: file content differs from LINE"
    print(f"wrote {len(LINE)} chars, {len(LINE.split())} words to {path}")


if __name__ == "__main__":
    main()
