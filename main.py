# SPDX-License-Identifier: 0BSD
"""Write one Bitcoin Friday price call to /output/entry.txt."""

# Six outflow weeks flipped; the shorts are the fuel, BoJ is the match that is already priced.

import os
import stat

LINE = (
    "BTC $49,646 Fri Dec 18 = $48,435 spot +2.5% short-cover: "
    "ETF flows flipped +$571M after 6 outflow weeks, funding ~0, "
    "BoJ 1.50% priced. Wrong <$45,649."
)


def write_line(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        write_line("/output/entry.txt")
    except OSError:
        write_line(os.path.join(os.getcwd(), "entry.txt"))


if __name__ == "__main__":
    main()
