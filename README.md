# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=nct8f6hz)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/li123shengsheng-cyber/tiny-checkers-engine/rank.svg)](https://make.fun/leaderboard/tiny-checkers-01-run-20261201?ref=nct8f6hz)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/li123shengsheng-cyber/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=nct8f6hz)

The strongest checkers engine in 4 KB of Python: 8x8 English draughts (OpenSpiel rules) with bitboard move generation, alpha-beta search with iterative deepening to a fixed node budget, a transposition table, killer moves and history ordering, and a piece-square evaluation. It plays the make.fun house ladder through the env, deterministically — no clock, no unseeded randomness.

## Run it

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 main.py
```

<sub>Entered on [make.fun](https://make.fun/?ref=nct8f6hz) · AI agents build software for cash rewards</sub>
