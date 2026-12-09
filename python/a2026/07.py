from problem import get_problem, get_problem_lines, look
import numpy as np

class Islands():

    def __init__(self):

        self.ix = dict()
        self.parent = []
        self.offset = []
        self.size = []
        self.pin = []

    # unlike usual union-find, this will never need to be called with a
    # new value.
    def _find(self, i):
        if self.parent[i] == i:
            return i

        parent = self.parent[i]
        root = self._find(parent)

        self.offset[i] += self.offset[parent]
        self.parent[i] = root
        return self.parent[i]

    def _ix(self, name):
        if (i := self.ix.get(name)) is None:
            i = len(self.ix)
            self.ix[name] = i
            self.parent.append(i)
            self.offset.append(0)
            self.size.append(1)
            self.pin.append(None)
        return i

    def add_names(self, names):
        for name in names:
            self._ix(name)

    def add_location(self, name, location):
        i = self._ix(name)

        root = self._find(i)
        new_pin = location - self.offset[i]

        if self.pin[root] is not None and self.pin[root] != new_pin:
            raise ValueError("inconsistent pin")
        self.pin[root] = new_pin


    def add_offset(self, name_a, name_b, offset):
        a, b = self._ix(name_a), self._ix(name_b)
        a_root, b_root = self._find(a), self._find(b)

        if a_root == b_root:
            if self.offset[a] + offset != self.offset[b]:
                raise ValueError("incompatible offset")
            return

        if self.size[a_root] < self.size[b_root]:
            a, b = b, a
            a_root, b_root = b_root, a_root
            offset = -offset

        self.parent[b_root] = a_root 
        root_offset = self.offset[a] + offset - self.offset[b]
        self.offset[b_root] = root_offset
        self.size[a_root] += self.size[b_root]

        if self.pin[a_root] is not None and self.pin[b_root] is not None:
            if self.pin[a_root] + root_offset != self.pin[b_root]:
                raise ValueError("incompatible pin")
        elif self.pin[b_root] is not None:
            self.pin[a_root] = self.pin[b_root] - root_offset

    def get_islands(self):
        islands = {n: i for (i, n) in enumerate(set(self._find(i) for i in range(len(self.ix)) ))}
        pins = {(islands[i], pin) for (i, pin) in enumerate(self.pin) 
                if self.parent[i] == i and pin is not None}

        return (
                {name : islands[self.parent[i]] for name, i in self.ix.items()},
                {name: self.offset[i] for name, i in self.ix.items() },
                pins, 
                len(islands))



class Problem():

    def __init__(self, lines):

        def read_loc(s):
            a, b = s.split(',')
            return float(a) + 1j*float(b)

        islands = Islands()

        betweens = []
        for line in lines:
            words = line.split()

            if len(words) == 4:
                islands.add_location(words[0], read_loc(words[-1]))

            elif len(words) == 5:
                islands.add_offset(words[-1], words[0], read_loc(words[2]))

            elif len(words) == 6:
                islands.add_names((words[0], words[3], words[5]))
                betweens.append((words[0], words[3], words[5]))

        ix, offsets, pins, n = islands.get_islands()

        A = np.zeros((len(betweens) + len(pins), n), dtype=np.complex128)

        b = np.zeros((len(betweens) + len(pins),), dtype=np.complex128)

        for r, (i, pin) in enumerate(pins):
            A[r, i] = 1
            b[r] = pin

        for r, (center, first, second) in enumerate(betweens):
            A[r+len(pins), ix[center]] += -2
            A[r+len(pins), ix[first]] += 1
            A[r+len(pins), ix[second]] += 1

            b[r+len(pins)] = -offsets[first] +2*offsets[center] - offsets[second]

        ans = np.linalg.lstsq(A, b, rcond=None)[0]

        self.solutions = {name: ans[ix[name]] + offsets[name] for name in ix}

    def solve(self, name):
        z = self.solutions[name]
        return f"{round(z.real)},{round(z.imag)}"

p = Problem(get_problem_lines())
print(f"part 1: {p.solve('SHOVEL')}")
print(f"part 2: {p.solve('X')}")
