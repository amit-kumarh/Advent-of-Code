import sys

with open(sys.argv[1]) as f:
    contents = f.read().strip().splitlines()
    grid = {
        complex(i, j): char
        for j, line in enumerate(contents)
        for i, char in enumerate(line)
    }

LEN = len(contents)

p1 = p2 = 0
filled = lambda x: grid.get(x, '.') == '#'
for i in range(LEN):
    for j in range(LEN):
        for size in range(1, LEN - max(i, j)):
            for rot in range(size):
                if (
                    filled((base := complex(i, j)) + rot)
                    and filled(base + size + rot * 1j)
                    and filled(base + (size - rot) * 1j)
                    and filled(base + size - rot + size * 1j)
                ):
                    if rot == 0:
                        p1 += 1
                    p2 += 1

print(p1, p2, sep='\n')
