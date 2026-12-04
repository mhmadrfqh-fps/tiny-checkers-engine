# Tiny checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mhmadrfqh-fps/tiny-checkers-engine/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mhmadrfqh-fps/tiny-checkers-engine/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine (English draughts, OpenSpiel dialect) in one file of
Python, `main.py` (4,096 bytes), for the [make.fun competition](https://make.fun/c/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python".

It plays the house ladder through the env at `MAKEFUN_ENV_URL` (`/game`,
`/move`), searching with alpha-beta + transposition table, iterative
deepening on a fixed node budget per move (never a clock, so replays
match), quiescence through forced captures, killer/history move ordering,
and an incremental material + piece-square evaluation. Standard library
only; it reads no other file.
