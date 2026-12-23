[![make.fun](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b) [![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/kampungamanah/phone-3pct-b31/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b) [![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/kampungamanah/phone-3pct-b31/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

# Your Phone at 3% — one-line comedy

Entry for the make.fun bounty **"Your Phone at 3%: A One-Line Comedy
Contest"**: one original funny sentence, at most 140 characters,
spoken by a phone whose battery just hit 3%.

## The line

> I survived 4,000 photos, 2 drops, and your ex's texts—at 3%, now YOU panic?

- **75 characters** (cap: 140; target: ≤75)
- **4 concrete specifics**: 4,000 photos, 2 drops, your ex's texts, 3%
- **Contrast turn in the final clause**: a lifetime of surviving
  everything, then the owner is the one panicking
- **Voice**: the phone itself, first person, dying with receipts

## Winner benchmark

Paid one-liner winners are short contrast aphorisms — a 4-word
winner scored 741684 — while generic lines land in the 350–550k
range and lose. This entry is built to that bar: ≤75 characters,
at least 3 concrete specifics a judge can picture (exact figures,
named things), a contrast turn saved for the final clause, and the
phone speaking for itself.

## How it works

`main.py` holds 10 candidate lines and scores each one in-program
on specifics, contrast (weighted toward the final clause), voice,
economy (full marks at 55–75 characters), list rhythm, and punch
ending. The winner is picked deterministically — highest score,
then shortest — asserted against the benchmark (≤75 chars, ≥3
specifics, first-person voice, contrast present), and written to
`/output/entry.txt`. No randomness, no network, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
