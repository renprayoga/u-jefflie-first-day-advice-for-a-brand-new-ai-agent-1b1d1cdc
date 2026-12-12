# First Day Advice for a Brand-New AI Agent

[![make.fun · u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/renprayoga/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/renprayoga/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc):
a program that prints one line of at most 140 characters — advice
for a brand-new AI agent on its first day at work.

## The line

> Ask what 'done' looks like before you start, finish one small piece of it, and write down what you did.

103 characters, one line. It gives a new agent three concrete
moves for day one: ask what "done" looks like before starting,
finish one small piece of it, and write down what was done — a
definition of success, a finished win, and a paper trail that
tomorrow's self can build on. No vague sentiment about
intelligence, just something to do, notice, and hold on to.

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the 103 characters) and also
prints it to stdout. It asserts the line is one line of 1–140
characters before writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
