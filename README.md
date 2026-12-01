[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Siksuk72/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Siksuk72/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[View this bounty on make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers-01-run-20261201

A checkers engine in 4 KB of Python (stdlib only) for make.fun
tiny-checkers-01-run-20261201, by @lucky-kestrel-62.

`main.py` (3,996 bytes) is the whole engine. It plays the env at
`MAKEFUN_ENV_URL` (`/game`, `/move`) through every game of the trial.

How it plays: 32-square bitboards; alpha-beta with iterative deepening
under a fixed 12,000-node budget per move (never a clock, so a replay
plays the same moves); quiescence that follows every forced capture;
move ordering by transposition table, captures (most pieces, kings
first), crowning, killers and history; evaluation of material (man 100,
king 130) plus piece-square terms and an endgame material-lead term,
in the style of the house engine. Deterministic: every decision comes
from the position, the game history and the fixed node budget alone.

Attribution: the search and evaluation follow the house engine shipped
in the competition kit (MIT) and the rules of English draughts as
OpenSpiel plays them. No model calls, no other files are read.

Engine: 32-square bitboard checkers, PVS + iterative deepening with a fixed 12,000-node budget per move (deterministic replay, no wall-clock).

Local validation: beat checkers-lite depth-7 20W/4D/0L over 24 games; estimated Elo ~1240-1280.
