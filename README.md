# six-week-flip

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/tukangfitnah/six-week-flip/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/tukangfitnah/six-week-flip/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One exact Bitcoin price call for Friday Dec 18, 2026: $49,646, spot $48,435 plus a 2.5% short-cover, because US spot ETF flows flipped to +$571M after six outflow weeks while funding sits near zero and the BoJ's expected 1.50% hike is priced in. Invalidation below $45,649, the Dec 11 low. The program writes that single line (150 characters) to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Python 3 standard library only; no network access. If `/output` is not writable, the line is written to `entry.txt` in the current directory instead.

## License

0BSD. See [LICENSE](LICENSE).
