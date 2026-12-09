#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry
Bounty: u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9

The program writes one line, 1-200 characters, to /output/entry.txt:
a funny Yelp review written by a dog about the doorbell.

The joke: the dog treats the doorbell as a rival and a toy at once.
It rings, the dog barks, it rings again — and the punchline re-reads
the whole standoff: the doorbell is the only toy in the house that
barks back. The five stars are part of the joke (the dog rates the
doorbell itself five stars), and "Would defend again" is the Yelp-style
sign-off, in the dog's own priorities: doorbells, barking, defending.
Original, written from scratch; no other entrant's text was copied.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-200 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "★★★★★ The doorbell rang, I barked, it rang again — turns out it's the only toy in this house that barks back. Would defend again."


def main():
    # Guard the gate the sealed scorer enforces: 1 to 200 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 199 characters.
    assert 1 <= len(LINE) <= 199, "entry line outside 1-199 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"
    assert LINE == LINE.strip(), "entry line must not start or end with whitespace"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 200, "entry.txt outside 1-200 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
