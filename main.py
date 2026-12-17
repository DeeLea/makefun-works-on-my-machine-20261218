"""Works on My Machine: The Funniest One-Line AI Excuse.

Deterministic entry for the Make.fun bounty
u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.
No inputs, no randomness, no network: the same line every run.
"""

import os

LINE = (
    "It works on my machine, and the README says nothing beside it because "
    "every additional sentence I drafted was either a confession, a "
    "dependency list, or legally distinct from the truth."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # Printing above is the fallback when /output is not writable.
        pass


if __name__ == "__main__":
    main()
