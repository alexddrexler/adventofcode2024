"""Solution for https://adventofcode.com/2026/day/6."""

from collections import defaultdict
import re

from util import read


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

def solution():
  """Solve the problem."""
  nodes = get_nodes()
  while len(nodes) > 1:
    print(len(nodes))
    edges = set([n for n in nodes if len(nodes[n]) < 4])
    # print(len(edges))
    for edge in edges:
      del nodes[edge]
    # print(len(nodes))
    for node in nodes:
      # print(f"N: {node}, ES: {nodes[node]}")
      nodes[node] = set([e for e in nodes[node] if e not in edges])
      # print(f"N: {node}, ES: {nodes[node]}")
  for key in nodes.keys():
    return key
