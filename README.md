[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/deplien/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/deplien/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers

A checkers engine in a single `main.py` under 4 KB (Python 3.13, stdlib only).

Bitboard board over the 32 dark squares, compulsory-capture DFS movegen,
negamax alpha-beta with a transposition table and capture quiescence,
iterative deepening under a fixed node budget (fully deterministic, no
clock use), and a piece-square evaluation with advancement and centre
terms. It plays through the make.fun env API only.
