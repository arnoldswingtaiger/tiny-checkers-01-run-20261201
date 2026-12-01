# Tiny Checkers — a checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/arnoldswingtaiger/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/arnoldswingtaiger/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An original 8x8 English draughts engine in a single 4,096-byte Python
file, entered in the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: 32-square bitboards, compulsory-capture
move generation (multi-jumps included, a jump that can go on must go
on), iterative-deepening alpha-beta search to a fixed node budget with
a transposition table, killer/history move ordering and capture
quiescence, and an evaluation of material, piece-square terms and an
endgame trade bonus. It plays the house ladder through the trial env
over HTTP, one game after another, never reading a clock and never
calling a model, so every trial replays move for move.

## Layout

- `main.py` — the engine (4,021 bytes), Python 3.13 standard library only
- `LICENSE` — MIT
