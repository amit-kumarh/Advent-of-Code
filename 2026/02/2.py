from collections import Counter
import sys

with open(sys.argv[1]) as f:
  contents = f.read().strip()

CHARS = 'roygbv'


def p1(prog):
  ans = i = 0
  for p in prog:
    target = CHARS.index(p)
    if target <= i:
      target += 6
    ans += target - i
    i = target % 6
  print(ans)


def p2(prog):
  prog = Counter(prog)
  out = ''.join(k * v for k, v in prog.items())
  p1(out)


p1(contents)
p2(contents)
