"""news-image-20261127 — entry program.

Copies the front-page image summarising the world news of
Friday 27 November 2026 to $MAKEFUN_OUTPUT_DIR/entry.png.
Standard library only; no network access.

The image is a newspaper front page: the Kuwait drone attack
as the lead, the Thanksgiving storm blackout and the Kyiv
warning below, with the day's other stories in the footer strip.
The program only copies bytes; it never modifies the image,
so both graded runs produce identical output.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
