from problem import get_problem_lines
from collections import defaultdict
from math import isqrt

import numpy as np
from numpy.linalg import solve


class Grid:
    def __init__(self, lines):
        edges = defaultdict(set)

        for line in lines:
            l, rr = line.split("-")
            for r in rr.split(","):
                edges[int(l)].add(int(r))
                edges[int(r)].add(int(l))

        n = isqrt(len(edges))
        grid = [[0 for _ in range(n)] for _ in range(n)]

        # needs to be called in correct order
        def set_grid(i, j, val):
            def remove_edge(id1, id2):
                edges[id1].discard(id2)
                edges[id2].discard(id1)

            grid[i][j] = val
            if i > 0:
                remove_edge(val, grid[i - 1][j])
            if j > 0:
                remove_edge(val, grid[i][j - 1])

        set_grid(0, 0, next(k for (k, v) in edges.items() if len(v) == 2))
        set_grid(0, 1, next(iter(edges[grid[0][0]])))

        for c in range(2, n):
            set_grid(
                0,
                c,
                next(x for x in edges[grid[0][c - 1]] if len(edges[x]) < 4),
            )

        for r in range(1, n):
            set_grid(r, 0, edges[grid[r - 1][0]].pop())
            for c in range(1, n):
                set_grid(r, c, edges[grid[r - 1][c]].pop())

        self.n = n
        self.grid = grid

    def part1(self):
        return self.grid[self.n // 2][self.n // 2]

    def lookup(self, val):
        for i in range(self.n):
            for j in range(self.n):
                if self.grid[i][j] == val:
                    return (i, j)

    def part2(self, target, initial):

        x1, y1 = self.lookup(1)
        x2, y2 = self.lookup(2)
        x3, y3 = self.lookup(3)

        xt, yt = self.lookup(target)

        A = np.array([[x1, x2, x3], [y1, y2, y3], [1, 1, 1]])
        b = np.array([xt, yt, 1])

        p2 = np.array(initial).T @ solve(A, b)

        return f"{round(p2[0])},{round(p2[1])}"


grid = Grid(get_problem_lines())

print(f"part 1: {grid.part1()}")
print(f"part 2: {grid.part2(2026, ((47, 30), (29, 59), (56, 35)))}")
