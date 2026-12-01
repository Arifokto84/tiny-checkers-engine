# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Arifokto84/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Arifokto84/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in under 4 KB of Python 3.13 stdlib.

`main.py` is the whole engine: 32-square board, full move generation
(compulsory captures, multi-jumps, crowning ends the move), negamax
alpha-beta with iterative deepening under a fixed node budget, capture-only
quiescence, transposition table, killer/history ordering and late move
reduction. Deterministic: no clock, no unseeded randomness. It talks to the
make.fun env at `MAKEFUN_ENV_URL` and plays the house ladder.

MIT licensed. Entry for tiny-checkers-01-run-20261201 as @arifokto.
