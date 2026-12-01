"""RealLifeReleaseNotes: one brutally honest changelog line.

The entry is a single fixed line of release notes for an everyday habit:
the 3:07 a.m. wake-up. The program writes exactly that line, and nothing
else, to entry.txt in the output directory.

The line is fixed on purpose. The competition grades the text, and the
program is run twice, so the output must be byte-identical on every run.
Deterministic by construction: no randomness, no network, no
third-party packages — standard library only.
"""

import os

ENTRY = "Fixed #4412: 3:07am wake-up no longer about anything in particular, just 3:07am."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
