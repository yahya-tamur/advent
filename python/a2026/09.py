from problem import get_problem_lines
import sys
from collections import defaultdict
from itertools import permutations

dirs = {'.': {1, -1, 1j, -1j},
        '|': {1, -1},
        '-': {1j, -1j},
        'F': {1, 1j},
        '7': {1, -1j},
        'L': {-1, 1j},
        'J': {-1, -1j},
        '#': set(),
        }

chrs = dict()
for c, ds in dirs.items():
    for p in permutations(ds):
        chrs[p] = c


step = (1, -1, 1j, -1j)

class Problem():
    def __init__(self, lines):
        G = dict()
        to_fill = 0
        for i in range(-1, len(lines)+1):
            for j in range(-1, len(lines[0])+1):
                if i in range(len(lines)) and j in range(len(lines[0])):
                    G[i+1j*j] = {*dirs[lines[i][j]]}
                    if lines[i][j] != '#':
                        to_fill += 1
                else:
                    G[i+1j*j] = set()
        self.G = G
        self.to_fill = to_fill

    def check_node(self, n):
        possible = {d for d in step if -d in self.G[n+d]}
        required = {d for d in possible if len(self.G[n+d]) == 2}
        return possible, required

    def p1_pass(self, nodes):
        nodes_ = set()
        added = set()
        for n in nodes:
            if len(self.G[n]) != 4:
                continue
            possible, required = self.check_node(n)

            if len(possible) < 2 or len(required) > 2:
                return False, [], added

            w = possible if len(possible) == 2 else required

            if len(w) == 2:
                added.add(n)
                self.G[n] = tuple(w)
                for d in step:
                    if len(self.G[n+d]) == 4:
                        nodes_.add(n+d)

        return True, nodes_, added

    def p1_fill(self, changes=None):
        if changes is not None:
            nodes = {n + d for d in step for n in changes if len(self.G[n + d]) == 4}
        else:
            nodes = {n for n, nd in self.G.items() if len(nd) == 4}

        added = set()

        while nodes:
            success, nodes, added_ = self.p1_pass(nodes)
            if not success:
                for n in added | added_:
                    self.G[n] = {*dirs['.']}
                return (False, [])
            added |= added_

        # cycle detection
        checking = {*added}
        if changes is not None:
            checking |= {*changes}

        while checking:
            start = checking.pop()
            i = 1
            # anything added has two edges
            prev = start
            curr = next(iter(start + d for d in self.G[start] if len(self.G[start + d]) == 2), None)
            if curr is None:
                continue
            while curr != start:
                new = next((curr + d for d in self.G[curr] if curr + d != prev), None)
                if new is None or len(self.G[new]) == 4:
                    break
                i += 1
                checking.discard(new)
                prev, curr = curr, new
            else:
                if i == self.to_fill:
                    return (True, added)
                for n in added:
                    self.G[n] = {*dirs['.']}
                return False, []

        return (True, added)

    def solve(self, solved=None):

        if solved is None:
            solved = sum(1 for v in self.G.values() if len(v) == 2)

        if solved == self.to_fill:
            return True

        options = None
        for n, d in self.G.items():
            if len(d) != 4:
                continue
            possible, required = self.check_node(n)
            if len(possible) == 3 and len(required) == 1:
                a, = required
                b, c = possible - required
                options = [{a, b}, {a, c}]
                break
        else:
            raise ValueError("heuristic failed")

        for option in options:
            self.G[n] = option
            success, added = self.p1_fill(changes=[n])
            if success:
                if self.solve(solved + len(added) + 1):
                    return True
            for x in added:
                self.G[x] = {*dirs['.']}
        self.G[n] = {*dirs['.']}
        return False


    def score(self):
        score = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}
        ans = 0
        for (z, d) in self.G.items():
            ans += (1 + int(z.real + 1000*z.imag))*score[chrs[tuple(d)]]

        return ans


    def unfilled(self):
        return sum(1 for z in self.G if len(self.G[z]) == 4)


p = Problem(get_problem_lines())
p.p1_fill()
print(f"part 1: {p.score()}")

x = p.unfilled()

if 1000 < x and x < 10_000:
    sys.setrecursionlimit(x + 100)

p.solve()
print(f"part 2: {p.score()}")
