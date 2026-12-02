"""Solution for https://adventofcode.com/2026/day/2#part2."""

import collections

from util import read


STEPS = {
  'r': 0,
  'o': 1,
  'y': 2,
  'g': 3,
  'b': 4,
  'v': 5
}


def get_dist(wps):
  cur = 0
  tot = 0
  for wp in wps:
    idx = STEPS[wp]
    if idx > cur:
      tot += idx - cur
    else:  # idx <= cur
      tot += 6 - cur + idx
    cur = idx
  return tot


def solution():
  """Solve the problem."""
  wps = read.read_input()
  c = collections.Counter(list(wps))
  desc_steps = "rvbgyo"
  new_wps = "".join([k * c[k] for k in desc_steps])

  return get_dist(new_wps)
