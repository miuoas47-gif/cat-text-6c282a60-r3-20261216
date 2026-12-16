#!/usr/bin/env python3
"""Write one 3 A.M. text message from a cat to entry.txt.

The joke is the cat's complete lack of self-awareness: it has spent
the night physically sitting on its sleeping human, silently judging
their dreams like a tiny therapist, and then texts to demand
boundaries -- as if the human were the one being invasive.
"""

import os

# Revised after a first run came in over the 120-character limit:
# cut "hey", "for an hour" and the connective tissue, broke the
# middle into deadpan fragments, and ended on the single-word
# demand "Boundaries." -- the punchline lands harder with no verb.
# Kept as one constant so the output is deterministic and
# byte-identical on every run.
LINE = (
    "u up? I've been sitting on your chest reviewing your dreams. "
    "The teeth-falling-out one? Concerning. Boundaries."
)


def output_dir() -> str:
    """Resolve the output directory from the grader's environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    # Exactly one line, UTF-8, with a single trailing newline.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
