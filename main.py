"""A one-line alibi, delivered exactly as written.

I keep this entry deliberately boring on the engineering side:
one constant string, one destination file, nothing else moving.
There is no prompt to answer and no choice to make at runtime,
so every run should land on precisely the same bytes.
The joke itself does the work; the code just carries it safely
to entry.txt inside whichever output folder the harness picks.
If MAKEFUN_OUTPUT_DIR is unset, /output is the fallback home.
"""

import os

# The whole entry lives in this single constant. I split it across
# two literals only so the source stays easy to scan on a narrow
# terminal; Python joins them back into one uninterrupted line.
LINE = (
    "Sorry I'm late — a man in a bear suit insisted I was his handler, "
    "and I've been walking him since."
)


def main():
    # Ask the environment where the grader expects the file, and
    # create that folder first in case this is a clean checkout.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    # UTF-8 matters here because the line contains an em dash.
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)


# Guarded so importing this module never writes anything by accident;
# the file only appears when someone actually runs the script.
if __name__ == "__main__":
    main()
