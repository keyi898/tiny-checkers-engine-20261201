# Tiny Checkers Engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/keyi898/tiny-checkers-engine-20261201/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/keyi898/tiny-checkers-engine-20261201/reward.svg)

A checkers engine in under 4 KB of Python: 32-square bitboards with full
multi-jump move generation, negamax alpha-beta search with a transposition
table and iterative deepening to a fixed node budget, quiescence through
forced captures, and material plus piece-square evaluation. It plays the
make.fun house ladder over the env protocol, searching to a fixed node
count (never a clock) so every move is deterministic.
