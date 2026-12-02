import sys

# sort instructions by COLS order, then run steps calculation again. or
# might even be able to be smart and just do single linear scan
# frequency of each one... then math...

COLS = dict([("r", 0), ("o", 1), ("y", 2), ("g", 3), ("b", 4), ("v", 5)])
NCOL = 6

def main():
  # this is a little jank lol
  order = list(COLS)[1:]
  order.append(list(COLS)[0])
  order.reverse()
  count = {x: 0 for x in order}
  for line in sys.stdin:
    line = line.strip()
    for c in line:
      count[c] += 1
  total = 0
  for col, count in count.items():
    if count == 0: continue
    # switching cost
    switch = (COLS[col] - (total % NCOL)) % NCOL
    total = (total + switch) if (switch > 0) else (total + NCOL)
    # then take the remaining actions (len-1 * NCOL)
    if count > 1: total += (count-1) * NCOL
  print(total)
  return total

if __name__ == '__main__':
    main()