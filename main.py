"""Write the entry line to entry.txt in the output directory.

The line is fixed text: no input, no randomness, no network, no clock.
Running this twice produces byte-identical output.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
and defaults to /output, where the grader reads entry.txt.
"""

import os

LINE = (
    "Sorry I'm late — a man in a bear suit insisted I was his handler, "
    "and I've been walking him since."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
