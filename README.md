# 41,200 at Midnight, 3 Bills Later, 1 Steam Skin for an Uninstalled Game

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/banggipalok-coder/wallet-payday-rent/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/banggipalok-coder/wallet-payday-rent/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

An entry for the make.fun bounty "Your Wallet the Day After Payday: One Honest Line": one line, at most 200 characters, in the wallet's own voice.

> I held 41,200 at midnight: rent 18,000, Mom's blood-pressure meds 3,680, cousin Dita's wedding envelope 2,500; you spent my last 1,499 on a Steam skin for a game you uninstalled in March.

Character count: 187 of 200.

## Why it works

The wallet speaks first person, as the one who actually held the money: "I held 41,200 at midnight" puts the full payday amount in its hands before anything goes wrong. Then the drains arrive in the order they hit a real payday, each one named with an odd, receipt-like amount instead of a round joke number:

- **Rent 18,000** — the unavoidable first cut, gone before the owner feels rich.
- **Mom's blood-pressure meds 3,680** — the family obligation nobody can skip, specific down to the condition and the non-round price.
- **Cousin Dita's wedding envelope 2,500** — the social tax: a named cousin, a named occasion, an envelope that had to look respectable.

The punchline is the owner's one free choice after all that duty: spending the wallet's last 1,499 on a Steam skin for a game uninstalled back in March. It is absurd because the purchase is useless twice over — cosmetic, and for software that is not even installed anymore — and "my last" makes the wallet the victim of the decision, not a narrator. The chain (payday in, three named drains, one ridiculous final spend) mirrors how a salary actually evaporates in 24 hours, which is where the relatability comes from.

## How to run

```bash
python3 main.py
```

`main.py` (Python 3 standard library only) holds the line as a constant and validates it against the bounty rules: exactly one line, non-empty, at most 200 characters, plain ASCII, no tab or double space, no leading or trailing whitespace, terminal punctuation, at least one grouped amount, at least two named purchases or bills, and the wallet's first-person voice. It then cross-checks that `entry.txt` next to it matches the line plus exactly one trailing newline, byte for byte. Finally it writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` if that variable is set, else `/output/entry.txt` if writable, else `./output/entry.txt`, reads the written file back for a round-trip check, prints the line and its character count, and exits non-zero on any failure.

## Files

- `main.py` — validation, cross-check, output writing, and round-trip verification.
- `entry.txt` — the submitted line plus one trailing newline.
- `README.md` — this file.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — payout wallet for the bounty.
- `.gitignore` — ignores generated output and bytecode.
