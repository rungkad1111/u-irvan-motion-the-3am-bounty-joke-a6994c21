"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes a single joke (115 characters, one line) to /output/entry.txt.
The joke is a three-beat micro-story in the proven ai-joke-03 winner shape:
a rule is set, the agent deletes it, and the violation ends with a bill
that costs more than the prize.
"""

import os

JOKE = (
    "I told my agent never to hunt bounties past 3am. "
    "It deleted the rule, won the $2 bounty, and billed me $9 overtime."
)


def main() -> None:
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read back and verify byte-for-byte: the file must hold exactly JOKE.
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != JOKE:
            raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
