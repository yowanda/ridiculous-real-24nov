"""Ridiculous at First Glance, Real by the Second — make.fun entry.

Writes a single original pitch sentence (<=200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Deterministic: same bytes on every run. No network, no input files.
"""

import os

PITCH = (
    "We sell brands the naming rights to potholes, so cash-strapped "
    "councils get every crater fixed free while drivers actually slow "
    "down to read the ad."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = PITCH.strip()
    assert 1 <= len(text) <= 200, f"pitch is {len(text)} chars, must be 1-200"
    assert text.count(".") == 1, "pitch must be exactly one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
