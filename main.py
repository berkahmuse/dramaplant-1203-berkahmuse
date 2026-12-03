"""Drama Queen Houseplant entry.

Writes one line in the voice of an unwatered houseplant to
/output/entry.txt, deterministically. Fixer revision: gate
check and byte-exact readback added below.
"""

import os

LINE = (
    "Nineteen days unwatered and the cactus gets my close-up? "
    "Watch this leading lady faint, darling — I won't spill a drop you never gave me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
