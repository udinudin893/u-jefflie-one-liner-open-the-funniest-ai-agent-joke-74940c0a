"""One-liner entry: an AI agent that cites itself as its own source.

The joke lands on the last word: the agent's "source" turns out to be
its own answer from yesterday, a self-referential hallucination loop.
The setup promises evidence; the turn reveals the evidence is the
agent quoting itself, which is exactly how these systems fail.
"""

import os

PUNCHLINE = (
    "My AI agent cited a source for its answer \u2014 I clicked the link, "
    "and the source was its own answer from yesterday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    assert 1 <= len(PUNCHLINE) <= 280, "joke must be 1-280 characters"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PUNCHLINE + "\n")


if __name__ == "__main__":
    main()
