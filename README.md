# Prize Selection Game

Two players take turns picking a prize from either end of a row. The higher total wins. You can play against a bot in the terminal, or pit strategies against each other.

## Run it

Python standard library only.

```bash
python main.py                  # play, or compare strategies from the menu
python quick_test.py            # quick check that everything runs
python experiments/measure.py   # reproduce the table below
```

## Strategies

| Strategy | Rule |
|---|---|
| Greedy | Take the larger of the two ends |
| Weighted | 80% the prize taken now, 20% the best end left afterwards |
| Adaptive | Greedy early, then weighted differently by game phase |

## What I found: greedy is not optimal

`experiments/measure.py` adds an optimal player (dynamic programming over the score difference) and compares it with the others. Prizes are random integers from 1 to 1000, with a fixed seed. Figures are win rates.

| First vs second | 10 prizes | 100 prizes |
|---|---|---|
| Greedy vs Greedy | 75.0 / 24.9 | 59.3 / 40.7 |
| Greedy vs Weighted | 77.4 / 22.6 | 69.3 / 30.7 |
| Greedy vs Adaptive | 75.0 / 24.9 | 63.7 / 36.3 |
| Weighted vs Greedy | 65.7 / 34.3 | 43.7 / 56.3 |
| Adaptive vs Greedy | 70.2 / 29.8 | 46.7 / 53.3 |
| **Optimal vs Greedy** | **100.0 / 0.0** | **100.0 / 0.0** |
| Greedy vs Optimal | 71.9 / 28.1 | 24.3 / 75.7 |

(2000 games per row for 10 prizes, 300 for 100 prizes.)

- **The one-step heuristics did not clearly beat greedy.** Weighted and Adaptive look one move ahead, which is not enough.
- **Looking to the end matters.** The optimal player, moving first, won every game in these runs.
- **Moving first helps, but less on longer rows** when both players use the same simple rule.

## Layout

- `game_logic/`: game rules and players
- `analysis/`: batch simulation and statistics
- `ui/`: terminal interface
- `old/`: earlier single-file versions

## Next

- Add the optimal player to the game menu
- Count ties separately in `GameRunner`, which currently records a tie as a second-player win
