from problem import get_problem_lines
from collections import Counter
from heapq import nlargest, nsmallest
from math import prod

l = [(v, int(k)) for (k, v) in Counter(get_problem_lines()).items()]

print(f"part 1: {prod(k for (v, k) in nlargest(3, l))}")
print(f"part 2: {prod(k for (v, k) in nsmallest(3, l))}")
