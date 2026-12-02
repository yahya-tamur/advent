from problem import get_problem

letters = "roygbv"
m = dict((v, k) for (k, v) in enumerate(letters))

inp = letters[0] + get_problem().strip()

steps = 0
for i in range(len(inp)-1):
    if m[inp[i+1]] <= m[inp[i]]:
        steps += 1

print(f"part 1: {steps*len(m) + m[inp[-1]]}")

# We can rearrange the characters, so that the if statement
# always passes, except for one red to non-red step.
# The small step at the end is then the smallest non-red color.

# Setting m["r"] to len(m) applies the correction for
# when there is no red to non-red step (when the input is all red)
# and correctly finds the minimum non-red color otherwise.

m[letters[0]] = len(m)

print(f"part 2: {(len(inp) - 2)*len(m) + min(m[c] for c in inp)}")
