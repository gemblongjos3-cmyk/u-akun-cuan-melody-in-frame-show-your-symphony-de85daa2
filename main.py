"""Entry for make.fun's "Melody in Frame: Show Your SYMPHONY Prelude Notes" bounty.

The program writes the notes of an original SYMPHONY prelude —
"Midnight Ascent" in A minor, 4/4, 14 notes with a leading-tone lift — to /output/entry.txt.
"""

import os

ENTRY = """SYMPHONY Prelude in A minor — "Midnight Ascent" — 4/4
A4 quarter
C5 quarter
E5 quarter
D5 quarter
C5 quarter
B4 quarter
A4 half
G#4 quarter
A4 quarter
E5 eighth
D5 eighth
C5 quarter
B4 half
A4 half"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning prelude, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
