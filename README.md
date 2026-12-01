# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/keyi898/tiny-checkers-engine-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/keyi898/tiny-checkers-engine-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python: 32-square bitboards with full
multi-jump move generation, negamax alpha-beta search with a transposition
table and iterative deepening to a fixed node budget, quiescence through
forced captures, and material plus piece-square evaluation. It plays the
make.fun house ladder over the env protocol, searching to a fixed node
count (never a clock) so every move is deterministic.

Entered in the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).
