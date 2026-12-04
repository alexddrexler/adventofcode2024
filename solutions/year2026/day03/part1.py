"""Solution for https://adventofcode.com/2026/day/3."""

from util import read


def solution():
  """Solve the problem."""
  num_squares = 0
  map = read.read_input_grid()
  for y in range(len(map) - 1):
    row = map[y]
    for x in range(len(row) - 1):
      if row[x] != "#":
        continue
      for i in range(x+1, len(row)):
        if row[i] != "#":
          continue
        diff = i - x
        if y + diff >= len(map):
          continue
        new_row = map[y+diff]
        if new_row[x] != "#":
          continue
        if new_row[i] != "#":
          continue
        # print(f"({x}, {y}), ({i}, {y+diff})")
        num_squares += 1
  return num_squares
