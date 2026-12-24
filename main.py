"""One funny line: late because the cat sat on your shoes.

Draft candidates:
1. Sorry, my cat is sitting on my shoes and won't move.
2. My cat fell asleep across both my shoes, one paw on each.
3. I am being held hostage by a cat who has claimed my footwear.

The second candidate has the specific image — one paw on each shoe —
that makes the excuse believable, so it is the starting point.

Revision: the draft described the cat but gave no reason the sender
could not just move her. The final line keeps the paw-on-each-shoe
detail, frames it as a message being sent while running late, and ends
on the invented treaty neither party remembers signing, which turns
cowardice into diplomacy.

Revision 2 (after running it): 144 chars, within the 159 cap. The
brief rewards warm shoes and the unblinking stare, both missing; the
cat is now awake, warming both shoes, and holding eye contact, so the
treaty punchline lands on a standoff instead of a nap.
"""

import os
from pathlib import Path

LINE = (
    "Running late: my cat is warming both my shoes, one paw on each, "
    "staring at me like moving her would break a treaty I don't "
    "remember signing."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
