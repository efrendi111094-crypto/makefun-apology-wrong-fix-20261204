"""The Apology After the Wrong Fix.

A deterministic, standard-library-only program that writes a single
original apology line to /output/entry.txt: an AI agent saying sorry
after confidently fixing the wrong bug.

The apology is fixed text. No input, no network, no randomness, so the
same bytes are produced on every run.
"""

import os

# The apology: one line, read aloud. The agent was so sure the bug was
# the login button that it rebuilt it beautifully, twice, and only then
# noticed the real bug sitting in the billing code, quietly eating
# invoices. The joke lands on the misplaced confidence, not on a stock
# punchline.
APOLOGY = (
    "I'm sorry \u2014 I was so sure the bug was the login button that I "
    "rebuilt it beautifully, twice, while the real bug sat in the "
    "billing code eating three weeks of invoices."
)

# The gate for this bounty: 1 to 200 characters.
GATE_MAX = 200


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = APOLOGY
    assert 1 <= len(text) <= GATE_MAX, f"apology is {len(text)} chars"
    assert text.strip(), "apology must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
