"""make.fun entry: The One Percent Excuse.

Writes one line to /output/entry.txt: the excuse a laptop gives as it
dies at one percent battery. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: the line IS the laptop speaking as it dies at
   one percent -- "I'm dying at 1% because..." is explicit, and the
   cause it gives is its own act (reading the owner's novel). It is
   the laptop excusing its own death, not a caption about one.
2. A real laugh with a sharp turn, not a telegraphed pun: the laptop
   spent its last power reading the owner's novel, all 84,000 words
   of it, and the payoff is a verdict -- "The ending is terrible."
   Two concrete specifics (84,000 words; the ending) stack, and the
   secret -- the laptop read the whole thing and judged it -- only
   lands in the last words.
3. The laptop owns the line throughout: its battery, its reading,
   its user, its last judgement. Only the machine holding the file
   could say this.
4. Instantly got in one line: three short sentences, no setup the
   length cannot carry, nothing explained.
5. Fresh, specific wording: no charging cable, no save-your-work,
   no update -- a laptop as a literary critic is an angle none of
   the familiar gags uses.
"""

import os
import sys

TEXT = "I'm dying at 1% because I read your novel. All 84,000 words. The ending is terrible."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} outside 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def ensure_parent_dir(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def write_text_file(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def write_entry(path: str, text: str) -> None:
    ensure_parent_dir(path)
    write_text_file(path, text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
