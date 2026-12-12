from problem import get_problem
from math import inf
import heapq as hq
from collections import deque
from itertools import count

class Problem():
    DIRS = (-1j, -1, 1j, 1) # see 'locs' and 'colocs'
    OP = (2, 3, 0, 1)

    def __init__(self, text):
        groups = [s.strip() for s in text.split('\n\n')]
        ix = dict()
        maps = []
        mundane_maps = []

        for i in range(0, len(groups), 3):
            ix[groups[i][6]] = len(ix)

        for k in range(1, len(groups), 3):
            maps.append({i+1j*j : ix[c]
                         for (i, line) in enumerate(groups[k].split('\n'))
                         for (j, c) in enumerate(line)
                         })

        for k in range(2, len(groups), 3):
            mundane_maps.append({i+1j*j
                         for (i, line) in enumerate(groups[k].split('\n'))
                         for (j, c) in enumerate(line)
                         if c == '.'
                         })

        self.n = groups[1].find('\n')

        self.locs = [
                self.n // 2,
                (self.n // 2)*1j,
                self.n // 2 + (self.n - 1)*1j,
                self.n - 1 + (self.n // 2)*1j
                ]

        self.colocs = {z: i for (i, z) in enumerate(self.locs)}

        self.maps = maps
        self.ix = ix

        self.edges = self.build_mundane_edges(mundane_maps)

    def build_mundane_edges(self, mundane_maps):
        edges = []
        for g in mundane_maps:
            edges.append([[inf for _ in self.locs] for _ in self.locs])
            for (r, start) in enumerate(self.locs):
                queue = deque([(start, 0)])
                seen = {start}
                while queue:
                    (z, n) = queue.popleft()
                    if (c := self.colocs.get(z)) is not None:
                        edges[-1][r][c] = n
                    for d in Problem.DIRS:
                        if z+d in g and (z + d) not in seen:
                            seen.add(z+d)
                            queue.append((z+d, n+1))
        return edges

    def print_edges(self):
        for name, index in self.ix.items():
            print()
            print(name)
            for e in self.edges[index]:
                print(e)

    def recurse(self):
        edges_ = []
        for m in self.maps:
            tb = count()
            edges_.append([[inf for _ in range(4)] for _ in range(4)])
            for r in range(4):
                edges_[-1][r][r] = 0
            for (r_start, z_start) in enumerate(self.locs[:-1]):
                seen = {(r_start, z_start): 0}
                queue = []
                for r_ in range(4):
                    if r_start == r_:
                        continue
                    dist = self.edges[m[z_start]][r_start][r_]
                    hq.heappush(queue,
                                (dist, next(tb), r_, z_start))
                    seen[(r_, z_start)] = dist

                while queue:
                    (dist, _, r, z) = hq.heappop(queue)
                    if dist > seen[(r, z)]:
                        continue
                    if (c := self.colocs.get(z)) is not None:
                        if r == c:
                            edges_[-1][r_start][c] = dist
                            continue

                    z_ = z + Problem.DIRS[r]
                    if z_ not in m:
                        continue

                    for c in range(4):
                        if Problem.OP[c] == r:
                            continue
                        dist_ = dist + self.edges[m[z_]][Problem.OP[r]][c] + 1
                        if (c, z_) in seen and seen[(c, z_)] <= dist_:
                            continue
                        seen[(c, z_)] = dist_
                        hq.heappush(queue, (dist_, next(tb), c, z_))
            for i in range(3):
                edges_[-1][3][i] = edges_[-1][i][3]
        self.edges = edges_

    def solve(self):
        # after 8 recursions, we do one more so edges['T'] contains the
        # distances for the whole map.
        for _ in range(9):
            self.recurse()
        return self.edges[self.ix['T']][0][Problem.OP[0]]

p = Problem(get_problem())


print(f"part 1: {p.solve()}")
#p.print_edges()
print(f"part 2: {0}")
