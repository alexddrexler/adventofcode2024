"""Solution for https://adventofcode.com/2026/day/5#part2."""

import re

from util import read


APPEND_RE = r"\[(\d*)]"
MULT_RE = r"\[\*(\d*)]"
DIV_RE = r"\[\/(\d*)]"
REPL_RE = r"\[(\d*)->(\d*)]"
OCT_RE = r"\[oct]"
BKSP_RE = r"\[bksp]"


def gen_append(inp):
  def append(val):
    return int(str(val) + str(inp))
  return append


def gen_mult(inp):
  def mult(val):
    return val * inp
  return mult


def gen_div(inp):
  def div(val):
    return int(val / inp)
  return div


def gen_repl(a, b):
  def repl(val):
    return int(str(val).replace(str(a), str(b)))
  return repl


def oct_button(val):
  return int(oct(val)[2:])


def bksp(val):
  trimmed = str(val)[:-1]
  if not trimmed:
    return 0
  return int(trimmed)


def parse_button(button):
  match = re.match(APPEND_RE, button)
  if match:
    return gen_append(int(match[1]))
  match = re.match(MULT_RE, button)
  if match:
    return gen_mult(int(match[1]))
  match = re.match(DIV_RE, button)
  if match:
    return gen_div(int(match[1]))
  match = re.match(REPL_RE, button)
  if match:
    return gen_repl(int(match[1]), int(match[2]))
  match = re.match(OCT_RE, button)
  if match:
    return oct_button
  match = re.match(BKSP_RE, button)
  if match:
    return bksp
  raise ValueError(f"Invalid button: {button}")


def solution():
  """Solve the problem."""
  data = read.read_input()
  buttons = [parse_button(b) for b in data.split(" ")]
  outs = {0}
  while True:
    new_outs = set()
    for out in outs:
      for button in buttons:
        val = button(out)
        if len(str(val)) < 5:
          new_outs.add(val)
    new_outs = new_outs.union(outs)
    if len(new_outs) == len(outs):
      return sum(new_outs)
    outs = new_outs
