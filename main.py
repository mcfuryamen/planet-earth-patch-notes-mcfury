"""Planet Earth v2.0 Patch Notes — one changelog line for the planet.

The entry is a single fixed patch note, chosen by Mika after three
judging rounds over 29 candidates: 25/25, the only line besides N-LIFT
to reach the maximum score, and it wins the formal tie-break on length
(93 characters against 100). This program writes exactly that line to
the output directory, with no trailing newline, so the file the judge
reads is exactly this string.
"""

import os

ENTRY = (
    "Fixed: Wi-Fi now works in the room you are actually in. "
    "Previously it worked everywhere else."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
