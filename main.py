# SPDX-License-Identifier: MIT
"""Write the one-line entry for First Paycheck: One Line.

The brief asks for the job, the amount, what the money bought, and
the detail that stayed. The line gives all four in one sentence:
two weeks bagging groceries at 16, $86.40, a $34.99 blue kettle for
his mother to replace the saucepan she heated water in — and the
kettle still whistling in her kitchen twenty years on. The small
sum against the lasting object is the point, and the closing words
("the first thing I paid for that stayed") turn back on the first
paycheck that opened the line.
"""

import os

LINE = (
    "My first paycheck, $86.40 for two weeks bagging groceries at 16, "
    "bought my mother a $34.99 blue kettle to replace the saucepan with "
    "the wobbling handle she heated water in; twenty years on it still "
    "whistles every morning in her kitchen — the first thing I paid "
    "for that stayed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
