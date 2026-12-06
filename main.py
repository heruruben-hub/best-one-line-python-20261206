"""Write the one-line entry for the Best One-Line Python competition.

The entry is a single Python expression (a Leibniz series for pi) kept
verbatim below; this script only validates its length, writes it (with
a trailing newline) to /output/entry.txt, and prints it.
"""

import os

ENTRY = "print(sum(4*(-1)**k/(2*k+1) for k in range(100000)))"


def main() -> None:
    assert len(ENTRY) <= 500, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
