"""Solution for https://adventofcode.com/2026/day/1."""
import collections

from util import read


def solution():
  """Solve the problem."""
  data = read.read_input()
  c = collections.Counter()
  for id in data.split("\n"):
    c[id] += 1

  out = 1
  for id, _ in c.most_common()[-3:]:
    out *= int(id)
  return out
