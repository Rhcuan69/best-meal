"""Write one sentence about the best meal ever had to /output/entry.txt.

Pure Python standard library only. Deterministic: the same bytes every run.
"""

import os

ENTRY = (
    "In a Bangkok alley at midnight, a vendor slid me pad see ew hissing "
    "from the wok, and I ate it standing up, smoke stinging my eyes, sauce "
    "on my chin, happier than at any white-tablecloth dinner."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
