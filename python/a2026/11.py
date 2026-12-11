from problem import get_problem, get_problem_lines, look

def part1(lines):
    acc = 2026

    for line in lines:
        if 'if' in line:
            line += " else acc"
        exec(line)
    return acc

def part2(lines):
    def apply_offset(intervals, sign, offset):
        if sign == 1:
            return [(l+offset, r+offset) for (l, r) in intervals]
        return [(-r+offset, -l+offset) for (l, r) in intervals[::-1]]

    def apply_if(intervals, cmp, offset, invert=False):
        if invert:
            if cmp == '<':
                offset -= 1
                cmp = '>'
            else:
                offset += 1
                cmp = '<'
        if cmp == '<':
            for i in range(len(intervals)):
                l, r = intervals[i]
                if r < offset:
                    continue
                if l >= offset:
                    return intervals[:i]
                return intervals[:i] + [(l, offset - 1)]
        else:
            for i in range(len(intervals)-1, -1, -1):
                l, r = intervals[i]
                if l > offset:
                    continue
                if r <= offset:
                    return intervals[i+1:]
                return [(offset+1, r)] + intervals[i+1:]
        return intervals[:]

    def merge(intervals1, intervals2):
        merged = sorted(intervals1 + intervals2)
        ans = []
        i = 0
        while i < len(merged):
            l, r = merged[i]
            while i+1 < len(merged) and merged[i+1][0] <= r + 1:
                i += 1
                r = merged[i][1]
            ans.append((l, r))
            i += 1
        return ans

    accs = [(2026, 2026)]
    for line in lines[::-1]:
        words = line.split()
        if words[2] == 'acc':
            sign = 1
            offset = int(words[4])
        else:
            sign = -1
            offset = int(words[2])

        accs_ = apply_offset(accs, sign, -sign*offset)

        if 'if' not in words:
            accs = accs_
        else:
            left = apply_if(accs_, words[-2], int(words[-1]))
            right = apply_if(accs, words[-2], int(words[-1]), invert=True)
            accs = merge(left, right)

    return sum((r+1 - l) for (l, r) in accs)


print(f"part 1: {part1(get_problem_lines())}")
print(f"part 2: {part2(get_problem_lines())}")
