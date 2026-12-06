# Gold or Bitcoin: One Line, One Year Out

[![make.fun](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/vedreal/gold-or-bitcoin-01/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/vedreal/gold-or-bitcoin-01/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

A make.fun bounty entry. The program writes one line of plain text to
`/output/entry.txt`, answering: a year from today, will gold or Bitcoin be the
better store of value, and why?

## The line

> Gold: Bitcoin's 50% crash below its $53,000 realised price is leverage unwinding; gold held $3,800, though real yields cap its upside.

134 characters, one line, no trailing newline issues, deterministic output.

## Why gold

Grounded in live market data from 6 December 2026:

- **Gold ~$3,795/oz**: down only ~11% over the past year (from ~$4,243), recovering
  from ~$3,600 on 1 December, after a January peak near $5,586. It fell and bounced.
- **Bitcoin ~$43,300**: down ~50% over the past year from its $126,080 all-time high,
  down ~27% in a single week, and trading **below its ~$53,000 realised price**,
  the average on-chain cost basis of its holders. The crash is a leverage and
  forced-selling unwind that is still running, with ETF outflows on a nine-day streak.
- A store of value must first survive, and over the last twelve months only gold did.
  The line faces gold's own risk honestly: rising real yields cap its upside.

See `candidates.md` for the ten candidate lines researched, each scored against
every criterion in the judge's rubric, and why this line won (25/25).

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

No network, no randomness, no dependencies beyond Python 3. The entry is a
constant string, so the output is byte-identical on every run. `main.py` also
self-checks the gate (1-140 characters, single line, not only whitespace)
before writing.

## License

MIT — see `LICENSE`.
