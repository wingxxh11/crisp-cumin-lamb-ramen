"""One-line ramen recipe entry.

Writes exactly one recipe line plus a trailing newline to /output/entry.txt,
creating /output if needed. UTF-8 encoded.
"""

import os

ENTRY = (
    "Sear 80g lamb mince, 1 tsp cumin, chili till edges crisp; "
    "add 500ml chicken stock, 2 tsp soy tare, thin noodles 90s, top scallion; "
    "1 tsp vinegar off-heat, richness coats, never greases, every strand."
)


def main():
    # Keep the entry to a single line: nonempty, short, and newline-free.
    if not ENTRY:
        raise ValueError("ENTRY must not be empty")
    if len(ENTRY) > 200:
        raise ValueError("ENTRY must be at most 200 characters")
    if "\n" in ENTRY:
        raise ValueError("ENTRY must not contain a newline")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
