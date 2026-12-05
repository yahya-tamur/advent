
# 🌟🌟🌟

from problem import get_problem
from collections import deque


def inject(indent, code):
    next_steps = []
    for s in get_problem().strip().split(' '):
        if len(s) == 3:
            next_steps.append(f"n*10 + {int(s[1])}")
        elif s[1] == '*':
            next_steps.append(f"n*{int(s[2])}")
        elif s[1] == '/':
            next_steps.append(f"n//{int(s[2])}")
        elif s[2:4] == '->':
            next_steps.append(f"int(str(n).replace('{s[1]}', '{s[4]}'))")
        elif s[1:-1] == 'oct':
            next_steps.append(f"int(oct(n)[2:])")
        elif s[1:-1] == 'bksp':
            next_steps.append(f"n // 10")
        else:
            raise ValueError(f"Couldn't parse instruction {s}")

    return "".join(f"{indent*' '}n_ = {n_}\n{code}\n" for n_ in next_steps)



exec("""
def p1():

    seen = bytearray(1_000)
    seen[0] = 1
    ans = 0

    queue = deque([(0, 0)])

    while queue:
        n, steps = queue.popleft()
""" + inject(8, """
        if not seen[n_]:
            seen[n_] = 1
            ans += n_
            if steps < 2:
                queue.append((n_, steps + 1))
""") + """
    return ans""")

print(f"part 1: {p1()}")

exec("""
def p2():
    seen = bytearray(10_000)
    seen[0] = 1
    ans = 0

    stack = [0]

    while stack:
        n = stack.pop()

""" + inject(8, """
        if n_ < 10_000 and not seen[n_]:
            seen[n_] = 1
            ans += n_
            stack.append(n_)
""") + """
    return ans""")

print(f"part 2: {p2()}")

