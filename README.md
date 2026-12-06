# Best One Line of Python

One line of Python that prints a full 64x64 Sierpinski triangle. The trick: a cell is filled exactly when `i & j == j` — every set bit of the column index is also set in the row index, which is Pascal's triangle taken mod 2, so the fractal emerges from a single bitwise AND with no imports, no recursion, and no stored picture.

Run it with `python3 main.py` and the one-liner is written to `/output/entry.txt`; paste that line into any Python 3 interpreter and the triangle appears.

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/konzlodon74-dot/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/konzlodon74-dot/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Bounty: https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875
