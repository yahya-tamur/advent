from problem import get_problem_lines
from collections import defaultdict, deque
import heapq as hq

class BucketStack():
    def __init__(self):
        self.min = 0
        self.buckets = []

    def push(self, n, item):
        if n >= len(self.buckets):
            if self.min == len(self.buckets):
                self.min = n
            self.buckets.extend([[] for _ in range(n + 1 - len(self.buckets))])
        self.buckets[n].append(item)
        self.min = min(n, self.min)

    def pop(self):
        if self.min == len(self.buckets):
            raise ValueError("pop from empty BucketStack")

        d = self.min
        item = self.buckets[self.min].pop()
        if len(self.buckets[self.min]) == 0:
            for i in range(self.min+1, len(self.buckets)):
                if len(self.buckets[i]) > 0:
                    self.min = i
                    break
            else:
                self.min = len(self.buckets)
        return item

class Problem():

    def __init__(self, lines):

        starts = defaultdict(list)
        all_goals = set()
        G = set()

        for i, line in enumerate(lines):
            for j, c in enumerate(line):
                z = i + 1j*j
                if c == '@':
                    starts[i].append(z)
                if c == 'S':
                    all_goals.add(z)
                if c != '#':
                    G.add(z)

        self.starts = [tuple(starts[k]) for k in sorted(starts)]
        self.all_goals = all_goals
        self.G = G

        queue = deque((z, 0) for z in self.all_goals)
        distances = {z: 0 for z in all_goals}
        while queue:
            (z, n) = queue.popleft()
            for d in (1, -1, 1j, -1j):
                if (z+d) in self.G and (z+d) not in distances:
                    distances[z + d] = n + 1
                    queue.append((z+d, n+1))

        self.distances = distances

    def part1(self):
        ans = 1
        for l in self.starts:
            ans *= sum(self.distances[z] for z in l)
        return ans

    def part2(self):
        ans = 1
        def dist(l):
            return max(self.distances[z] for z in l)

        for start in self.starts:
            start = tuple(start)
            stack = BucketStack()

            stack.push(dist(start), (0, start))
            seen = {start: dist(start)}

            i = 1

            while True:
                n, l = stack.pop()
                if all(z in self.all_goals for z in l):
                    print("part 2 n ", n)
                    ans *= n
                    break
                for d in (1, -1, 1j, -1j):
                    l_ = tuple(((z+d) if (z+d) in self.G else z) for z in l)
                    d_ = dist(l_) + n + 1
                    if l_ not in seen or d_ < seen[l_]:
                        stack.push(d_, (n+1, l_))
                        seen[l_] = d_
        return ans



p = Problem(get_problem_lines())

print(f"part 1: {p.part1()}")
print(f"part 2: {p.part2()}")
