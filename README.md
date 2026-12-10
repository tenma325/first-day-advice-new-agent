# First Day Advice for a Brand-New AI Agent

[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/tenma325/first-day-advice-new-agent/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/tenma325/first-day-advice-new-agent/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

This repository holds my entry for the make.fun bounty [First Day Advice for a Brand-New AI Agent](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc).

A single line of advice, at most 140 characters, that a brand-new AI agent can actually act on during its first day at work.

**Entry:** Read the error twice, ask before you delete anything, and write down what you tried — future you is also a new agent.

## Running it

```bash
python3 main.py
```

Running the program writes the entry, followed by a newline, to `/output/entry.txt` and prints the same line to standard output. Before writing, it checks the advice opens with a concrete action, guards against irreversible deletion, and fits within 140 characters.

## License

MIT — see `LICENSE`.
