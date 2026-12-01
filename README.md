# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wantakimax6/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wantakimax6/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Ftiny--checkers--engine-blue)](https://github.com/wantakimax6/tiny-checkers-engine)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A checkers engine in **4,061 bytes of Python** for the [make.fun bounty
**tiny-checkers-01-run-20261201**](https://make.fun/bounty/tiny-checkers-01-run-20261201)
("The strongest checkers engine in 4 KB of Python"). It plays 8x8 English
draughts against the house ladder through the env at `MAKEFUN_ENV_URL`.

## How it plays

- **Bitboards** over the 32 dark squares, with precomputed step/jump tables.
- **Negamax alpha-beta** with iterative deepening to a **fixed 50,000-node
  budget per move** — fully deterministic, no clock, no randomness, so a
  replayed trial plays the same moves.
- **Transposition table** with bound flags, capture-only **quiescence**,
  and move ordering by captures taken and crowning.
- **Evaluation**: material (man 100, king 200) plus piece-square tables for
  men (advancement, back-rank guard) and kings (centralisation), computed
  with byte lookup tables for speed.
- **Rules**: compulsory captures, maximal multi-jumps, crowning ends the
  move, 40-ply no-capture and 400-ply draws, exactly as the env's referee
  plays them. Move generation was verified against the published perft
  sequence (7, 49, 302, 1469, 7361, 36768) and against the env's own legal
  move lists over full practice trials.

## Local results

Practice trials run locally against the kit's env (`practice/trial-0` and
`trial-1`): **Elo 1138–1143** on trial-0, **1047** on trial-1, with about
230 s of the 360 s trial clock used and no move slower than 0.4 s.

## Files

- `main.py` — the whole engine (4,061 bytes, Python 3.13 stdlib only)
- `README.md` — this file
- `LICENSE` — MIT
