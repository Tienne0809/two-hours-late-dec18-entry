#!/usr/bin/env python3
"""Two hours late, one perfect excuse: the wedding-dress window climb.

A rescue nobody can blame you for, with the twist saved for the
final two words so the whole excuse re-reads at the end.
"""

import os

LINE = (
    "Sorry I'm two hours late: my neighbour locked herself out in her "
    "wedding dress, so I climbed in through the window — wearing mine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
