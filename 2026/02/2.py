from collections import Counter
import sys

with open(sys.argv[1]) as f:
  prog = f.read().strip()

CHARS = 'roygbv'


def dist(target, curr):
  if target <= curr:
    target += 6
  return target - curr


def p1(prog):
  ans = i = 0
  for p in prog:
    target = CHARS.index(p)
    ans += dist(target, i)
    i = target % 6
  print(ans)


def p2(prog):
  prog = Counter(prog)
  out = ''
  out += 'r' * prog['r']
  out += 'v' * prog['v']
  out += 'b' * prog['b']
  out += 'g' * prog['g']
  out += 'y' * prog['y']
  out += 'o' * prog['o']
  p1(out)


p1(prog)
p2(prog)
