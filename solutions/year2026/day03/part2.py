"""Solution for https://adventofcode.com/2026/day/3#part2."""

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
      for j in range(y, len(map)):
        for i in range(x + 1, len(row)):
          if map[j][i] != "#":
            continue
          diff_x = i - x
          diff_y = j - y
          p3_x = x - diff_y
          if p3_x < 0:
            continue
          p3_y = y + diff_x
          if p3_y >= len(map):
            continue
          if map[p3_y][p3_x] != "#":
            continue
          p4_x = p3_x + diff_x
          p4_y = p3_y + diff_y
          if p4_y >= len(map):
            continue
          if map[p4_y][p4_x] != "#":
            continue
          # print(f"({x}, {y}), ({p4_x}, {p4_y})")
          num_squares += 1
  return num_squares
