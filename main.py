"""Fastest maze shortest-path solver.

Bidirectional breadth-first search, expanding the smaller frontier one
whole level at a time, over a padded byte grid.

Layout trick: a maze chunk (rows joined by '\\n') already has stride
C + 1, where the newline at the end of each row acts as a wall column.
Copying the chunk into a zero-filled bytearray offset by one stride
adds a wall row above and below, so every neighbour of every real cell
is in bounds and offsets +-1 / +-stride never wrap around an edge:
left of column 0 is the previous row's newline (or the top wall row),
right of the last column is that row's newline (or a zero pad cell).

Cell codes after translating the whole input once (a C-speed pass):
0 = wall / padding, 1 = open, 2 = visited from S, 3 = visited from E,
10 = newline separator (treated as a wall).  S and E are marked 2 / 3
before the search, so no other codes occur during it.  A parallel list
holds the distance of each visited cell from its own side; it is read
only when the two searches touch.

Correctness of stopping: after a level is expanded, every cell with
distance <= da from S and every cell with distance <= db from E is
visited.  Any S-E path of length L <= da + db must already have
produced a meeting candidate <= L (the first cell of the path visited
from E has a predecessor visited from S that has been expanded, or
vice versa), so once a candidate best <= da + db is known it is the
shortest path.  A candidate found while expanding a level is at most
(new da) + db, so the search stops right after the first level that
touches the other side, having taken the minimum over that level.
If a frontier empties with no candidate, E is unreachable.
"""

import os
import sys

# '#' -> 0 (wall), '.' -> 1 (open); 'S', 'E', '\\n' unchanged.
_TABLE = bytes(
    0 if i == 35 else 1 if i == 46 else i for i in range(256)
)


def solve_maze(chunk):
    """Shortest S->E moves in one translated maze chunk, or -1."""
    nl = chunk.find(10)
    stride = (nl if nl >= 0 else len(chunk)) + 1
    grid = bytearray(len(chunk) + 1 + 2 * stride)
    grid[stride:stride + len(chunk)] = chunk
    dist = [0] * len(grid)
    s = chunk.find(83) + stride  # 'S'
    e = chunk.find(69) + stride  # 'E'
    grid[s] = 2
    grid[e] = 3
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    best = 1 << 30
    while fa and fb:
        if best <= da + db:
            break
        if len(fa) <= len(fb):
            nd = da + 1
            nxt = []
            append = nxt.append
            for u in fa:
                nb = u - 1
                g = grid[nb]
                if g == 1:
                    grid[nb] = 2
                    dist[nb] = nd
                    append(nb)
                elif g == 3:
                    cand = nd + dist[nb]
                    if cand < best:
                        best = cand
                nb = u + 1
                g = grid[nb]
                if g == 1:
                    grid[nb] = 2
                    dist[nb] = nd
                    append(nb)
                elif g == 3:
                    cand = nd + dist[nb]
                    if cand < best:
                        best = cand
                nb = u - stride
                g = grid[nb]
                if g == 1:
                    grid[nb] = 2
                    dist[nb] = nd
                    append(nb)
                elif g == 3:
                    cand = nd + dist[nb]
                    if cand < best:
                        best = cand
                nb = u + stride
                g = grid[nb]
                if g == 1:
                    grid[nb] = 2
                    dist[nb] = nd
                    append(nb)
                elif g == 3:
                    cand = nd + dist[nb]
                    if cand < best:
                        best = cand
            fa = nxt
            da = nd
        else:
            nd = db + 1
            nxt = []
            append = nxt.append
            for u in fb:
                nb = u - 1
                g = grid[nb]
                if g == 1:
                    grid[nb] = 3
                    dist[nb] = nd
                    append(nb)
                elif g == 2:
                    cand = nd + dist[nb]
                    if cand < best:
                        best = cand
                nb = u + 1
                g = grid[nb]
                if g == 1:
                    grid[nb] = 3
                    dist[nb] = nd
                    append(nb)
                elif g == 2:
                    cand = nd + dist[nb]
                    if cand < best:
                        best = cand
                nb = u - stride
                g = grid[nb]
                if g == 1:
                    grid[nb] = 3
                    dist[nb] = nd
                    append(nb)
                elif g == 2:
                    cand = nd + dist[nb]
                    if cand < best:
                        best = cand
                nb = u + stride
                g = grid[nb]
                if g == 1:
                    grid[nb] = 3
                    dist[nb] = nd
                    append(nb)
                elif g == 2:
                    cand = nd + dist[nb]
                    if cand < best:
                        best = cand
            fb = nxt
            db = nd
    return best if best < (1 << 30) else -1


def solve_all(data):
    """Answers for every maze in the file bytes, in order."""
    answers = []
    for chunk in data.translate(_TABLE).split(b"\n\n"):
        if chunk.endswith(b"\n"):
            chunk = chunk[:-1]
        if chunk:
            answers.append(solve_maze(chunk))
    return answers


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out = "\n".join(map(str, solve_all(data))) + "\n"
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out_name, "w") as f:
            f.write(out)
    else:
        # Local-testing fallback only; the grader always provides /input.
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.write("\n".join(map(str, solve_all(data))) + "\n")


if __name__ == "__main__":
    main()
