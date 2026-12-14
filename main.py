"""Taste of Home: One Line, One Trick.

Writes one home recipe line naming a dish and the single trick that
makes it taste like home, to /output/entry.txt per the harness.
"""

import os

ENTRY = (
    "Grandma's sambal terasi: fry chillies, shallots and shrimp paste "
    "40 seconds in her blackened wok until sizzling, brick-red and smoky; "
    "she never washed it, that crust was thirty years of Sundays."
)


def validate(text):
    if not 1 <= len(text) <= 200 or not text.strip():
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
