"""Your Houseplant's One-Line Review of You — make.fun entry.

The houseplant gives its caretaker a two-star review: the watering reads
like an apology, the fortnight of neglect goes unmentioned to guests, and
the plant has outlived three of its predecessors — the windowsill is
mine now. Writes exactly one line to the output file.
"""

import os
import shutil

TEXT = "Two stars. He waters me like he's apologising, forgets me for a fortnight, then tells guests I'm thriving. I've outlived three of his plants \u2014 the windowsill is mine now."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the dir itself,
    # so a stale entry from a previous run cannot survive into this one.
    for entry in os.listdir(out_dir):
        path = os.path.join(out_dir, entry)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    # Gate: the entry must be a single line of 1-199 characters.
    assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
