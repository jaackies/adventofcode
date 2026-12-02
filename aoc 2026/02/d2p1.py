import sys

# should be able to do this with maths?

COLS = dict([("r", 0), ("o", 1), ("y", 2), ("g", 3), ("b", 4), ("v", 5)])
NCOL = 6

def main():
  loc = 0
  total = 0
  for line in sys.stdin:
    line = line.strip()
    for c in line:
      step = (COLS[c] - loc) % NCOL
      total = (total + step) if (step > 0) else (total + NCOL)
      loc = COLS[c]
  print(total)

# (location + step) % N = goal 
# step = goal - location?
# 1 - 0 = 1
# 4 - 1 = 3
# 4 - 4 = 0
# 4 + 6 - 4 = 6 -- case for if same location
# 4 - 5 = -1
# -1 % 6 = 5
# step = (goal - location) % N 

if __name__ == '__main__':
    main()