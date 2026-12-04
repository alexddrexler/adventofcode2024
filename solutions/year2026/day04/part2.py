"""Solution for https://adventofcode.com/2026/day/4#part2."""

from util import read


def has_seq_break(bar, seq_len):
  seq = bar[:seq_len]
  for i in range(len(bar)):
    val = bar[i]
    if val == "?":
      continue
    seq_pos = i % seq_len
    if seq[seq_pos] == "?":
      seq[seq_pos] = val
    if seq[seq_pos] != val:
      # print(f"Seq break at {i}: {bar}, {seq}")
      return True
  return False


def get_sequence_len(barcode):
  bar = list(barcode)
  for i in range(1, len(bar)):
    if not has_seq_break(bar, i):
      return i
  return len(bar)


def solution():
  """Solve the problem."""
  barcodes = read.read_input()
  barcode = barcodes.replace("\n", "")
  return get_sequence_len(barcode)
