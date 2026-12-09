from problem import get_problem_lines
from math import isqrt

class Problem():
    def __init__(self, lines):
        seed, start, length = (l.split()[-1] for l in lines)
        self.seed = seed
        self.start = int(start)
        self.length = int(length)

    def get_letter(self, k):
        if k < len(self.seed):
            return self.seed[k]
        l = (-1 + isqrt(1 + 8*(k - len(self.seed)))) // 2
        # n = length(seed), T(n) = n'th triangular number
        # s[l:2l+1] = s[n+T(l) : n + T(l+1)], reversed.
        # so: find k - (n + T(l));
        #s[2l - that] = s[k]
        return self.get_letter(2*l - k + len(self.seed) + (l*(l+1)//2))


    def naive(self, k):
        seed = self.seed + self.seed[0]
        i=1
        while len(seed) <= k:
            seed = seed + seed[2*i:i-1:-1]
            i += 1

        return seed[k]

    def solve(self, offset):
        return ''.join(self.get_letter(k) for k in
                range(self.start+offset-1, self.start+offset+self.length-1))

p = Problem(get_problem_lines())

print(f"part 1: {p.solve(0)}")
print(f"part 2: {p.solve(100000000000000)}")
