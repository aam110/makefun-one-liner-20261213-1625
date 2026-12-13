"""Taste of Home: One Line, One Trick.

Writes one home recipe line (165 chars) to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR. The trick: fry the curry paste
a full 11 minutes, until the oil splits red — that is the taste of home.
"""

import os

LINE = (
    "Our chicken curry is home when Mum fries the paste 11 minutes till "
    "the oil splits red and sizzles, then summons us with the ladle "
    "raised like she's stopping traffic."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
