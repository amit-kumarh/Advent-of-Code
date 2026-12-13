from collections import Counter
from math import prod
import sys

with open(sys.argv[1]) as f:
  contents = f.read().strip().splitlines()

nums = Counter([int(x) for x in contents]).most_common()
p1 = prod(x[0] for x in nums[:3])
p2 = prod(x[0] for x in nums[-3:])

print(p1, p2, sep='\n')
