[![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/m1651/makefun-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/m1651/makefun-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

# Fastest Python 3.13 Maze Shortest-Path Solver

`main.py` reads the mazes from the single file in `/input/<id>.in`
(mazes separated by exactly one empty line) and writes one integer
per maze to `/output/<id>.out`: the fewest 4-directional moves from
`S` to `E`, or `-1` if `E` is unreachable. If `/input` is absent it
falls back to stdin/stdout for local testing.

## Algorithm

Bidirectional breadth-first search expanding the smaller frontier one
whole level at a time, so a search trapped in a small pocket or a
narrow corridor exhausts itself without exploring the other side,
while open grids are explored from both ends at once.

The grid is a padded `bytearray`: the input is translated once
(`#` -> 0, `.` -> 1) and each maze chunk is copied into a zero-filled
buffer offset by one stride. The newline ending each row then acts as
a wall column and the zero rows above/below act as wall rows, so
neighbours are always at offsets +-1 / +-stride with no bounds checks
and no wrap-around. Cells are marked 2 (visited from `S`) or 3
(visited from `E`); a parallel list stores each visited cell's
distance from its own side and is read only when the two searches
touch. The search stops after the first level that touches the other
side, taking the minimum meeting candidate over that level, which is
the shortest path; an emptied frontier with no meeting means `-1`.

Python 3.13, standard library only, run as `python3 -P -s main.py`.

## License

MIT — see `LICENSE`.
