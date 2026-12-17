#!/usr/bin/env python3
"""Cold brew concentrate entry for make.fun.

Writes the single entry line to /output/entry.txt and falls back to
output/entry.txt when /output is not writable. Running it also prints the
line and its character count so the cap can be checked by eye.
"""

from pathlib import Path

ENTRY = (
    "Grind 100 g coffee as coarse as raw sugar, add 800 g cold water, "
    "steep 16 hours in the fridge, strain twice, dilute 1 part to 3. "
    "Salt the grounds, not the cup, to kill bitterness."
)

MAX_CHARS = 180

# Tokens the brief asks for: coffee mass, water mass, grind cue, steep time,
# dilution ratio and the anti bitterness secret.
REQUIRED = ("100 g coffee", "800 g cold water", "coarse", "16 hours", "1 part to 3", "salt")


def check_entry(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http" in text or "www." in text:
        raise ValueError("entry must not contain links")
    if "-" in text or "\u2013" in text or "\u2014" in text:
        raise ValueError("entry must not use dashes as punctuation")
    lowered = text.lower()
    missing = [token for token in REQUIRED if token not in lowered]
    if missing:
        raise ValueError(f"entry is missing required detail: {missing}")


def write_entry(text: str) -> Path:
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt to /output or output")


def main() -> None:
    check_entry(ENTRY)
    target = write_entry(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}/{MAX_CHARS}")
    print(f"written to: {target}")


if __name__ == "__main__":
    main()
