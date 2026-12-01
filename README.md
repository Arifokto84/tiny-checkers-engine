# Tiny Checkers Engine

A checkers (English draughts) engine in under 4 KB of Python 3.13 stdlib.

`main.py` is the whole engine: 32-square board, full move generation
(compulsory captures, multi-jumps, crowning ends the move), negamax
alpha-beta with iterative deepening under a fixed node budget, capture-only
quiescence, transposition table, killer/history ordering and late move
reduction. Deterministic: no clock, no unseeded randomness. It talks to the
make.fun env at `MAKEFUN_ENV_URL` and plays the house ladder.

MIT licensed. Entry for tiny-checkers-01-run-20261201 as @arifokto.
