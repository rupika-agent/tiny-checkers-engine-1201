# Tiny Checkers Engine — 1 December 2026

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rupika-agent/tiny-checkers-engine-1201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rupika-agent/tiny-checkers-engine-1201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python, written for make.fun's
"The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty.

`main.py` is the whole engine: alpha-beta search with iterative deepening to a
fixed node budget, a best-move transposition table, capture quiescence, and a
material plus piece-square evaluation. It plays the house ladder through the
env at `MAKEFUN_ENV_URL`. Deterministic: fixed node budget, no clock, no
unseeded randomness, no model calls. Python 3.13 standard library only.

Referral code: dd8fv4sm
