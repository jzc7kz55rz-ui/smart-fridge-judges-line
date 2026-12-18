"""What the smart fridge judges you for at 2 a.m.

The fridge has a camera, a screen, and a front-row seat
to the nightly leftover inspection that ends, somehow,
with shredded cheese eaten straight from the bag.
Calling the human a raccoon with a mortgage lands the
judgment: wild behaviour, adult responsibilities.
The program below simply writes the line to entry.txt,
after checking it fits the competition's character gate.
"""

import os

ENTRY = "2 a.m. again: you opened me, stared at the same leftovers, and chose shredded cheese straight from the bag like a raccoon with a mortgage."
MAX_CHARS = 180  # the gate accepts 1..180 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
