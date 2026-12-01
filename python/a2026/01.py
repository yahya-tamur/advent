from problem import get_problem_lines
from collections import Counter
from heapq import nlargest

l = [(v, int(k)) for (k, v) in Counter(get_problem_lines()).items()]

p1 = nlargest(3, l)

print(f"part 1: {p1[0][1]*p1[1][1]*p1[2][1]}")

l = [(-v, k) for (v, k) in l]
p2 = nlargest(3, l)

print(f"part 2: {p2[0][1]*p2[1][1]*p2[2][1]}")
