from problem import gpl

g = {i + 1j*j for (i, line) in enumerate(gpl()) for (j, c) in enumerate(line) if c== '#'}

p1 = 0

p2 = 0
for a in g:
    for b in g:
        if a == b:
            continue

        h = b - a
        c = b + 1j*h
        d = c - h

        if c in g and d in g:
            if h.real == 0 or h.imag == 0:
                p1 += 1
            p2 += 1

print(f"part 1: {p1 // 4}")
print(f"part 2: {p2 // 4}")
