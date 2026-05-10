# Fuzzy Set Operations

A = {'x1': 0.2, 'x2': 0.5, 'x3': 0.8}
B = {'x1': 0.6, 'x2': 0.4, 'x3': 0.3}

# Union
print("Union:")
for i in A:
    print(i, max(A[i], B[i]))

# Intersection
print("\nIntersection:")
for i in A:
    print(i, min(A[i], B[i]))

# Complement of A
print("\nComplement of A:")
for i in A:
    print(i, 1 - A[i])

# Difference A-B
print("\nDifference A-B:")
for i in A:
    print(i, min(A[i], 1 - B[i]))


# Cartesian Product (Fuzzy Relation)
print("\nCartesian Product:")
R = {}
for i in A:
    for j in B:
        R[(i, j)] = min(A[i], B[j])
        print((i, j), R[(i, j)])


# Another Relation
C = {'y1': 0.7, 'y2': 0.5}

print("\nSecond Relation:")
S = {}
for i in B:
    for j in C:
        S[(i, j)] = min(B[i], C[j])
        print((i, j), S[(i, j)])


# Max-Min Composition
print("\nMax-Min Composition:")
for x in A:
    for z in C:
        values = []
        for y in B:
            values.append(min(R[(x, y)], S[(y, z)]))
        print((x, z), max(values))