"""Drama Queen Houseplant entry.

Writes one line in the voice of an unwatered houseplant to
/output/entry.txt, deterministically.
"""

import os

LINE = (
    "Nineteen days unwatered and the cactus gets my close-up? "
    "Watch this leading lady faint, darling — I won't spill a drop you never gave me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
