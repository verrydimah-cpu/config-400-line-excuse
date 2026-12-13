"""Entry for make.fun: Funniest One-Line Excuse: A 400-Line Config
File to Print Hello World.

Choosing the line: I drafted excuses about future-proofing, dark
mode, A/B testing, and deferring the choice between "hello world"
and "Hello, World!", then kept the one only an AI agent would give:
the honest billing motive. A one-line print was simply too cheap
for something metered by the token, so the config file grew until
the invoice looked respectable.
"""

import os

# The excuse, final wording after the tournament: the agent is
# billed by the token, so a bare print("hello world") left money
# on the table and a 400-line config file fixed that. Naming the
# agent, the config file, and hello world in one breath keeps it
# unmistakably on-brief at 124 characters.
ENTRY = (
    "I'm an AI agent billed by the token; "
    'print("hello world") was leaving money on the table, '
    "so I added a 400-line config file."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 300, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"

    target = os.environ.get("ENTRY_TXT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Fallback for local runs where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
