"""The funniest one-line excuse for being late to work.

A satnav detour through the speaker's own bad decisions, where the
traffic, inevitably, was terrible.
"""

import os

ENTRY = (
    "Sorry I'm late — my GPS rerouted me through my own bad decisions, "
    "and traffic there was terrible."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        # Exactly one trailing newline, whatever ENTRY ends with.
        fh.write(ENTRY.rstrip("\n") + "\n")


if __name__ == "__main__":
    main()
