import sys

# find 3 most common IDs in the list, multiply them all.
# counting sort? radix sort?

def intoBucket(array, i):
  # where i is the key for the digit
  buckets = [[] for _ in range(10)]
  m = 11
  for a in array:
    buckets[int(a[i])].append(a)
  if (i + 1) < 3:
    for n in range(10):
      buckets[n] = intoBucket(buckets[n], i+1)
  return buckets

def solve(IDs):
  buckets = buckets = intoBucket(IDs, 0)
  # buckets are all sorted
  freqMap = {} # index is frequency of items
  for b0 in buckets:
    for b1 in b0:
      for b2 in b1:
        if len(b2) > 0:
          if int(len(b2)) not in freqMap: freqMap[int(len(b2))] = []
          freqMap[int(len(b2))].append(b2[0])
  keys = sorted(freqMap, reverse=True)
  ans = 1
  i = 0
  print("--")
  while True:
    for k in keys:
      print(freqMap[k])
      for num in freqMap[k]:
        i += 1
        ans *= int(num)
        print(f"{i}: {num}")
        if i >= 3: return ans
      print("---")
  return ans

def main():
  IDs = []
  for line in sys.stdin:
    line = line.strip()
    IDs.append("{:0>3}".format(line))
  ans = solve(IDs)
  print(f"answer is: {ans}")

# if __name__ == '__main__':
main()