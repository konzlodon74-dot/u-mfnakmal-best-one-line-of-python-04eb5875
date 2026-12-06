"""Entry for the best-one-line-of-python bounty.

Writes one single line of Python to /output/entry.txt. The line prints a
64x64 Sierpinski triangle using nothing but the bitwise test i & j == j
(j's bits are a subset of i's bits — Pascal's triangle mod 2). No imports,
no recursion, no stored picture: the fractal falls out of one AND.
"""

import os

LINE = "for i in range(64): print(''.join('█' if i&j==j else ' ' for j in range(64)))"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
