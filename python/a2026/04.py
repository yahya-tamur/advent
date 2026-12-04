
# 🌟🌟🌟

from problem import gpl

def solve(inp):
    for n in range(1, len(inp)):
        for start in range(n):
            if len(set(inp[start::n]) - {'?'}) > 1:
                break
        else:
            return n
    return len(inp)

print(f"part 1: {sum(solve(line) for line in gpl())}")


import numpy as np
from scipy.fft import rfft, irfft, next_fast_len

def abs2(A):
    return A.real**2 + A.imag**2

# equivalent to 'solve'.

def fft_solve(inp):

    L = next_fast_len(2*len(inp) - 1, real=True)

    inp = np.frombuffer(inp.encode(), np.uint8)

    Xhat = [rfft((inp == ord(c)).astype(float), L) for c in 'roygbv']

    ok = irfft(abs2(sum(Xhat)) - sum(abs2(Xh) for Xh in Xhat), L)[:len(inp)] < 0.5

    for k in range(1, len(inp)):
        if all(ok[k::k]):
            return k
    return len(inp)

print(f"part 2: {fft_solve(''.join(gpl()))}")
