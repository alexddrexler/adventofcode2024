"""Solution for https://adventofcode.com/2026/day/6#part2."""

from collections import defaultdict
import math
import re

from util import read

X1 = 47
Y1 = 30
X2 = 29
Y2 = 59
X3 = 56
Y3 = 35


def get_min_distance(nodes, node1, node2):
  seen = {node1}
  nexts = [(node1, 0)]
  while nexts:
    next, dist = nexts.pop()
    if next == node2:
      return dist
    unseen_nodes = [n for n in nodes[next] if n not in seen]
    seen.update(unseen_nodes)
    nexts = [(n, dist+1) for n in unseen_nodes] + nexts
  return None


def get_nodes():
  data = read.read_input()
  nodes = defaultdict(set)
  for row in data.split("\n"):
    match = re.match(r"(\d+)-((?:\d+|,)+)", row)
    if not match:
      raise ValueError(f"Bad row: {row}")
    a = match[1]
    bs = match[2]
    for b in bs.split(","):
      nodes[a].add(b)
      nodes[b].add(a)
  return nodes


def get_pos_coords(dist, x, y):
  coords = set()
  for x_diff in range(dist + 1):
    y_diff = dist - x_diff
    coords.update({(x+x_diff, y+y_diff), (x+x_diff, y-y_diff), (x-x_diff, y+y_diff), (x-x_diff, y-y_diff)})
  return coords

def solution():
  """Solve the problem."""
  nodes = get_nodes()
  dist_from_1 = get_min_distance(nodes, "1", "2026")
  dist_from_2 = get_min_distance(nodes, "2", "2026")
  dist_from_3 = get_min_distance(nodes, "3", "2026")
  pos_coords = get_pos_coords(dist_from_1, X1, Y1)
  pos_coords = pos_coords.intersection(get_pos_coords(dist_from_2, X2, Y2))
  pos_coords = pos_coords.intersection(get_pos_coords(dist_from_3, X3, Y3))
  return pos_coords


# def find_2026(coord_1, coord_2, coord_3, coord_2026, width):
#   x_1, y_1 = coord_1
#   x_2, y_2 = coord_2
#   x_3, y_3 = coord_3
#   x_2026, y_2026 = coord_2026

#   while True:
#     # actual pos
#     x_diff = 47 - x_1
#     y_diff = 30 - y_1
#     if x_2 == 29 - x_diff and y_2 == 59 - y_diff:
#       if x_3 == 56 - x_diff and y_3 == 35 - y_diff:
#         return x_2026 + x_diff, y_2026 + y_diff
#     # inverse
#     x_diff = 30 - x_1
#     y_diff = 47 - y_1
#     if x_2 == 59 - x_diff and y_2 == 29 - y_diff:
#       if x_3 == 35 - x_diff and y_3 == 56 - y_diff:
#         return y_2026 + y_diff, x_2026 + x_diff
#     # tilt
#     print("TILT!")
#     old_x_1 = x_1
#     x_1 = width - 1 - y_1
#     y_1 = old_x_1
#     old_x_2 = x_2
#     x_2 = width - 1 - y_2
#     y_2 = old_x_2
#     old_x_3 = x_3
#     x_3 = width - 1 - y_3
#     y_3 = old_x_3
#     old_x_2026 = x_2026
#     x_2026 = width - 1 - y_2026
#     y_2026 = old_x_2026


# def solution():
#   """Solve the problem."""
#   nodes = get_nodes()
#   coord_1 = None
#   coord_2 = None
#   coord_3 = None
#   coord_2026 = None
#   # init array
#   width = int(math.sqrt(len(nodes)))
#   row = 0
#   col = 0
#   # build empty array
#   array = []
#   for _ in range(width):
#     array.append([None,] * width)
#   # find first corner.
#   curr_node = None
#   for node in nodes:
#     if len(nodes[node]) == 2:
#       curr_node = node
#   # init vars
#   seen = {curr_node,}
#   array[row][col] = curr_node
#   if curr_node == "1":
#     coord_1 = (row, col)
#   elif curr_node == "2":
#     coord_2 = (row, col)
#   elif curr_node == "3":
#     coord_3 = (row, col)
#   elif curr_node == "2026":
#     coord_2026 = (row, col)
#   while not all([coord_1, coord_2, coord_3, coord_2026]):
#     print(f"{row}, {col}: {curr_node}")
#     next_nodes = [n for n in nodes[curr_node] if n not in seen]
#     print(len(next_nodes))
#     if row == width - 1:  # last row
#       # once in last row, there is always only one unseen next node.
#       curr_node = next_nodes[0]
#       col += 1
#     elif len(next_nodes) == 1:  # end of row
#       # node at beginning of row will only have one unseen next node.
#       first_node = array[row][0]
#       curr_node = [n for n in nodes[first_node] if n not in seen][0]
#       row += 1
#       col = 0
#     else:
#       next_adjacencies = 2
#       if col == width - 2: # second to end of row
#         next_adjacencies = 1
#       found_next = False
#       for nn in next_nodes:
#         if nn in seen:
#           raise ValueError(f"{nn} in SEEN")
#         nn_nns = [n for n in nodes[nn] if n not in seen]
#         if len(nn_nns) == next_adjacencies:
#           curr_node = nn
#           col += 1
#       if not found_next:
#         raise ValueError(f"No next node found in: {next_nodes}")
#     seen.add(curr_node)
#     array[row][col] = curr_node
#     if curr_node == "1":
#       coord_1 = (row, col)
#     elif curr_node == "2":
#       coord_2 = (row, col)
#     elif curr_node == "3":
#       coord_3 = (row, col)
#     elif curr_node == "2026":
#       coord_2026 = (row, col)

#   return find_2026(coord_1, coord_2, coord_3, coord_2026, width)
