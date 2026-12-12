#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes exactly one line (<=140 chars) to /output/entry.txt: advice
for a brand-new AI agent on its first day at work.

The line is built as three concrete moves a new agent can actually
do on day one: ask what "done" looks like before starting, finish
one small piece of it, and write down what was done — so the agent
walks away with a definition of success, one finished win, and a
paper trail tomorrow-it can build on. No trailing newline: the
gate counts every character.
"""

import os

LINE = (
    "Ask what 'done' looks like before you start, "
    "finish one small piece of it, and write down what you did."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be exactly one line"
    # The grader mounts its output dir at /output and also exports it
    # as MAKEFUN_OUTPUT_DIR; prefer the variable when it is set so the
    # file lands in the scored artifact dir in either layout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
