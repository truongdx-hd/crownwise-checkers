# crownwise-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/truongdx-hd/crownwise-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/truongdx-hd/crownwise-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts engine in under 4 KB of Python: bitboard alpha-beta search with a transposition table and a
small neural evaluation trained from self-play. It plays by node count, so a game replays move for move.

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

## What is in the repository

- `main.py` is the entry itself: `pack-src.py` after `makefun compress`.
- `pack-src.py` is the readable program: the trained weights, the move generator, the evaluation and the search.

## How it spends its time

Search is limited by nodes, not by seconds. Each move gets a node budget: a fixed total for the whole trial,
divided by an estimate of the moves still to come, with a floor and a ceiling. The one exception is a safety net:
if the server reports that the trial clock is running low, the budget drops to the floor.

## How strong it is

On two local practice trials against the kit's own server it rated about 1494 Elo, computed with the BayesElo
model from the rules. This is a small sample, so read it as a rough figure and not as the leaderboard score.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
