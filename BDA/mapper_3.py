# Matrix Multiplication - Mapper
# Input: JSON matrices A and B
# Output: (i,j)\tpartial_product


# Command:
# cat input_3.json | python mapper_3.py | sort | python reducer_3.py

import sys
import json

data = json.load(sys.stdin)

A = data["A"]
B = data["B"]

for i in range(len(A)):
    for k in range(len(A[0])):
        for j in range(len(B[0])):
            print(f"{i},{j}\t{A[i][k] * B[k][j]}")