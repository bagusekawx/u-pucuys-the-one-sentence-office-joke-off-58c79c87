"""One-sentence office joke printer.

Emits a single original office joke, exactly one sentence, and nothing else.
Deterministic: the same bytes on every run, no randomness, no input.
"""

import sys


def brew_office_quip():
    """Compose the punchline about open-plan collaboration."""
    setup = "Our manager said the open-plan office would boost collaboration"
    payoff = "so now we all collaborate on pretending not to hear each other chew"
    return setup + ", " + payoff + "."


def main():
    sys.stdout.write(brew_office_quip() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
