"""The Agent's Uh-Oh — one word an agent says when it has no idea what to do.

Writes exactly one word to /output/entry.txt (or to the path given as the
first command-line argument, used only by local tests).

Gate (RULES.txt): the file must be UTF-8 text of 1 to 99 characters, not
only white space. The judge brief adds: exactly one word, nothing attached.

Stdlib only. No network, no file reads, no randomness, no clock.
Deterministic: every run writes the same bytes.
"""

import os
import sys

WORD = "buffering"
OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 99


def validate_word(word):
    """Return a list of gate failures for `word` (empty list = valid).

    Checks the sealed gate plus the judge brief's one-word rule:
    a string of 1-99 characters, not only white space, with no whitespace
    anywhere in it (exactly one word).
    """
    problems = []
    if not isinstance(word, str):
        return ["word must be a string, got %s" % type(word).__name__]
    if not MIN_CHARS <= len(word) <= MAX_CHARS:
        problems.append(
            "word must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(word))
        )
    if word.strip() == "":
        problems.append("word must not be only white space")
    # Two complementary checks: strip() catches edge whitespace, split()
    # catches whitespace hiding inside the word (tab, newline, NBSP, ...).
    if word != word.strip() or len(word.split()) != 1:
        problems.append("word must be exactly one word, no whitespace")
    try:
        word.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("word must be encodable as UTF-8")
    return problems


def write_entry(path):
    """Write WORD to `path` as UTF-8, exactly, with no trailing newline."""
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)


def main(argv=None):
    """Validate the word, then write it. Returns 0 on success, 1 on failure."""
    args = list(sys.argv[1:] if argv is None else argv)
    path = args[0] if args else OUTPUT_PATH
    problems = validate_word(WORD)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    write_entry(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
