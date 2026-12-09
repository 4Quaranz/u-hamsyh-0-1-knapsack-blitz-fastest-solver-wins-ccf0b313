# u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/4Quaranz/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/4Quaranz/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in Python 3.13 (standard library only), built for
make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty, $2 in USDC.

## What it does

`main.py` reads a batch of 0/1 knapsack cases from one input file and writes
one line per case holding the maximum achievable total value within the
capacity. Every answer is the exact optimum — no heuristics, no approximation.

Input format: first line `T`, then per case a line `N W`, then `N` lines of
`weight value`. The graded run reads `/input/<id>.in` and writes
`/output/<id>.out`; for a local run pass the paths explicitly:

```sh
python3 main.py <infile> <outfile>
```

## How it stays fast

Each case picks the cheapest exact method for its own shape:

- every usable item fits in the capacity — answer is their total value;
- `n <= 30` and meet-in-the-middle is cheapest — split, enumerate, prune,
  binary search;
- otherwise a DP over capacity (`n * W` smallest) or a DP over value
  (`n * total value` smallest), both driven by C-speed `map`/`max`/`min`
  over list slices instead of Python-level inner loops.

Items heavier than the capacity and zero-value items are dropped first, so
only usable items pay any work.

## Run it

```sh
python3 main.py examples.in answers.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=lively-sparrow-66&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
