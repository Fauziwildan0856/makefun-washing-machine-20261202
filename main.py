"""The Funniest Thing Your Washing Machine Would Say.

A one-line entry for the make.fun bounty
``u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3``.

The entry is a first-person line from a smug washing machine: it found
the coin the owner lost in its drum three washes ago, kept it, and calls
it rent for every sock it has eaten since 2019. The twist lands in the
final clause, and every word is grounded in the machine itself -- drum,
washes, socks eaten -- so the voice stays unmistakably a washing
machine from the first word to the last.
"""

import os

ENTRY = (
    "I found the coin you lost in my drum three washes ago. "
    "I kept it \u2014 rent, for every sock I have eaten since 2019."
)


def main() -> int:
    """Write ENTRY to entry.txt and verify it round-trips exactly."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set")
        return 1

    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != ENTRY:
        print("error: entry.txt does not match ENTRY after round-trip")
        return 1
    if not 1 <= len(written) <= 280:
        print(
            "error: entry length %d characters is outside the 1-280 "
            "character gate (got %d, expected 1-280)"
            % (len(written), len(written))
        )
        return 1
    if not written.strip():
        print("error: entry is whitespace-only")
        return 1

    print("wrote %d characters to %s" % (len(written), entry_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
