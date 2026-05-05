# Matrix Multiplication - Reducer
# Input: (i,j)\tpartial_products
# Output: (i,j)\tfinal_value

import sys

results = {}

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    key, value = line.split("\t")
    i, j = map(int, key.split(","))
    results[(i, j)] = results.get((i, j), 0) + float(value)

rows = max(i for i, j in results) + 1
cols = max(j for i, j in results) + 1

print("\nResult Matrix C = A x B:\n")
for i in range(rows):
    row = [int(results[(i, j)]) for j in range(cols)]
    print(row)
print()