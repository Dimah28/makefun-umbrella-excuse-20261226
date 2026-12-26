#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse to /output/entry.txt.

Deterministic, stdlib only: the same sentence, byte-identical on
every run, inside the 1-200 character gate. Built for the published
judge brief, in its order: the umbrella speaks for itself about
flipping in a downpour; the premise is shameless yet almost
reasonable (it kept its side of the deal, the sideways gust broke
the deal first); the detail is everyday and specific (a hundred
drizzles, the bus stop, the puddle); and the punchline lands last,
leaving the owner to negotiate with the puddle. One sentence only.
"""
import os

# "broke it first" is the shameless turn: the umbrella blames the
# gust for breaking their deal, so flipping becomes self-defense.
ENTRY = (
    "I kept my side of the deal through a hundred drizzles, but that "
    "sideways gust at the bus stop broke it first, so I flipped and "
    "left you to negotiate with the puddle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
