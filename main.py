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


def validate_pitch(text: str) -> None:
    """Runtime validation: pitch must be a single non-empty sentence
    of at most 200 characters. Raises ValueError otherwise."""
    if not text:
        raise ValueError("pitch must not be empty")
    if len(text) > 200:
        raise ValueError(f"pitch is {len(text)} chars, must be <= 200")
    # Exactly one sentence: a single terminal punctuation mark ('.')
    # at the very end, and no other sentence terminators anywhere.
    if not text.endswith("."):
        raise ValueError("pitch must end with a single sentence terminator")
    if text.count(".") != 1:
        raise ValueError("pitch must be exactly one sentence")
    if any(ch in text for ch in "!?"):
        raise ValueError("pitch must be exactly one sentence")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = PITCH.strip()
    validate_pitch(text)
    # Deterministic byte write: exact UTF-8 bytes of the pitch, no
    # timestamps, randomness, or trailing newline.
    payload = text.encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
