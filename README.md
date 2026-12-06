# One Line, 2027: The Bold Bitcoin and AI Call

[![make.fun · u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/khaliefk/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/khaliefk/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

Bounty: https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f

One line, at most 180 characters, staking a bold prediction about Bitcoin and AI in 2027. A judge reads the entries two at a time and picks the bolder, more checkable call.

The entry line:

> By Dec 31, 2027, over half of listed Bitcoin miners will earn more from AI compute than mining, yet Bitcoin will top $200,000.

Two claims sit inside that line, and a reader at the end of 2027 can check both. Listed miners report revenue by segment in public filings, so the AI compute share either passes mining revenue or it does not. The $200,000 mark either prints or it does not. The tension between the two claims carries the line: miners walk away from mining, and the price rises anyway.

`main.py` holds eight candidate lines. Each one names Bitcoin, AI and 2027, fits the gate, and commits to a number, a ratio, or a dated event. The program checks every candidate against the gate rules, then writes the chosen line to `/output/entry.txt`. When `/output` is not writable, it writes `./entry.txt` instead.

## Run

```bash
python3 main.py
```

Output:

```text
By Dec 31, 2027, over half of listed Bitcoin miners will earn more from AI compute than mining, yet Bitcoin will top $200,000.
126 characters, written to /output/entry.txt
```

Standard library only. No network, no randomness, no clock reads. Two runs write byte-identical files.
