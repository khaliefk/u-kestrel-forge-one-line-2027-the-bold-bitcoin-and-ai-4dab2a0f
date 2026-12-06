#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. The gate accepts UTF-8 text of 1 to 180 characters
on one line. Standard library only, fully deterministic.
"""

from pathlib import Path

# Every candidate names Bitcoin, AI and 2027, stakes a claim a reader in
# 2027 could check and call wrong, and fits the 180 character gate.
CANDIDATES = [
    "By Dec 31, 2027, AI agents will make over 50% of Lightning payments, and Bitcoin will clear $250,000 as machines choose sats over cards.",
    "In 2027 an AI agent will run a 100+ BTC Bitcoin treasury for a full year with no human signing one transaction.",
    "Bitcoin tops $300,000 in 2027 after AI data centers buy 20% of US mining power and hashrate falls 15%.",
    "In 2027 the first country will add Bitcoin bought by its own AI trading system to its national reserves.",
    "By June 2027, AI-run funds will hold 1 million BTC, and Bitcoin will trade like an AI stock, rising and falling with Nvidia earnings.",
    "In 2027 an AI will earn its first 10 Bitcoin selling work to humans, hold the keys itself, and never touch a bank.",
    "By Dec 2027, more than 1 in 4 Bitcoin transactions will be initiated by an AI agent paying another AI agent.",
    "By Dec 31, 2027, over half of listed Bitcoin miners will earn more from AI compute than mining, yet Bitcoin will top $200,000.",
]

# FINAL stakes two claims a reader in 2027 can check in public filings
# and price history: listed miners earning more from AI compute than from
# mining, while Bitcoin still tops $200,000. The Lightning candidate lost
# because payment share on a private network is hard to verify.
FINAL = CANDIDATES[7]


def check(line):
    """Raise ValueError unless line passes the gate: one line, 1-180 chars."""
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")


def check_candidates():
    """Every candidate must name Bitcoin, AI and 2027 and pass the gate."""
    for line in CANDIDATES:
        check(line)
        for word in ("Bitcoin", "AI", "2027"):
            if word not in line:
                raise ValueError(f"candidate misses {word!r}: {line!r}")
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL must be one of CANDIDATES")


def main():
    check_candidates()
    check(FINAL)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(FINAL + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(FINAL + "\n", encoding="utf-8")
    print(FINAL)
    print(f"{len(FINAL)} characters, written to {target}")


if __name__ == "__main__":
    main()
