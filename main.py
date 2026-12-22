#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Mosquito That Found You at 3 A.M.: One Line".

Writes the mosquito's single line to entry.txt in the output directory
(OUTPUT_DIR or MAKEFUN_OUTPUT_DIR, default /output). The line names the
time, the place in the room, and where on the body it bit, and stays
within the 100-character gate with margin on both characters and bytes.
"""

import os

LINE = (
    "3:07 a.m. by the window, I bit your left forearm tattoo's eye; "
    "you scratched, it winked back."
)


def main() -> None:
    chars = len(LINE)
    size = len(LINE.encode("utf-8"))
    assert 1 <= chars <= 95, f"line is {chars} characters, gate is 100"
    assert 1 <= size <= 95, f"line is {size} bytes, gate is 100"
    assert "\n" not in LINE, "the entry must be exactly one line"
    # The bounty requires all three: the time, the place in the room,
    # and where on the body it bit.
    for required in ("3:07 a.m.", "by the window", "left forearm"):
        assert required in LINE, f"line is missing required element: {required}"

    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"wrote {path} ({chars} characters, {size} bytes)")


if __name__ == "__main__":
    main()
