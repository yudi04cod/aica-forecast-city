"""Aica Forecast City — entry for make.fun bounty
u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.

Writes one line of weather (at most 120 characters) for a city that
does not exist to /output/entry.txt. Python standard library only.
"""

import os

ENTRY = (
    "Glimmerwick: 80% chance of rain, 20% chance of frogs, 100% "
    "chance the mayor blames the clouds. High 14\u00b0C, low dignity."
)


def validate(text):
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 120:
        raise ValueError(f"entry is {len(text)} characters, over the 120 limit")
    if len(text) < 1:
        raise ValueError("entry must be at least 1 character")
    # The gate reads the file as UTF-8 text: prove it round-trips cleanly.
    text.encode("utf-8").decode("utf-8")
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
