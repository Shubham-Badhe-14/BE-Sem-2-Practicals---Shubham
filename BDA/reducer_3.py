# Matrix Multiplication - Reducer
# Input: (i,j)\tpartial_products
# Output: (i,j)\tfinal_value

import sys
from collections import defaultdict

result = defaultdict(float)

for line in sys.stdin:
    if not line.strip():
        continue

    key, value = line.strip().split("\t")
    result[key] += float(value)

# print matrix
keys = [k.split(",") for k in result.keys()]
rows = max(int(i) for i, j in keys) + 1
cols = max(int(j) for i, j in keys) + 1

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(result.get(f"{i},{j}", 0)))
    print(row) 