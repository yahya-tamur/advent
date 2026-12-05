from problem import get_problem
from collections import deque

# s starts and ends with [ and ]
def parse(s):
    if len(s) == 3:
        a = int(s[1])
        return lambda n: n * 10 + a
    if s[1] == '*':
        a = int(s[2:-1])
        return lambda n: n * a
    if s[1] == '/':
        a = int(s[2:-1])
        return lambda n: n // a
    if s[2:4] == '->':
        a = s[1]
        b = s[-2]
        return lambda n: int(str(n).replace(a, b))
    if s[1:-1] == 'oct':
        return lambda n: int(oct(n)[2:])
    if s[1:-1] == 'bksp':
        return lambda n: n // 10
    raise ValueError(f"Couldn't parse instruction {s}")

instrs = [parse(w) for w in get_problem().strip().split(' ')]

p1 = {0}

queue = deque([(0, 0)])

while queue:
    n, steps = queue.popleft()

    for instr in instrs:
        n_ = instr(n)

        if steps < 2 and n_ not in p1:
            queue.append((n_, steps + 1))

        p1.add(n_)

print(f"part 1: {sum(p1)}")


p2 = {0}

queue = [0]

while queue:
    n = queue.pop()

    for instr in instrs:
        n_ = instr(n)
        if len(str(n_)) > 4 or n_ in p2:
            continue
        p2.add(n_)
        queue.append(n_)

print(f"part 2: {sum(p2)}")

