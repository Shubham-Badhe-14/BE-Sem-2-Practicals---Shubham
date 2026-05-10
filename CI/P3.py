#  To apply the artificial immune pattern recognition to perform a task of structure damage Classification.


import numpy as np

# Training data
X = np.array([
    [15, 1.2],
    [12, 2.0],
    [9, 3.0]
])

# Labels
Y = ["Healthy", "Minor Damage", "Severe Damage"]

# Initialize antibodies
antibodies = X + np.random.normal(0, 0.5, X.shape)

# Training
for _ in range(5):

    for i in range(len(X)):

        # Find closest antibody
        distances = np.linalg.norm(antibodies - X[i], axis=1)
        best = np.argmin(distances)

        # Clone + mutate
        clone = antibodies[best] + np.random.normal(0, 0.2, 2)

        # Replace with better clone
        if np.linalg.norm(clone - X[i]) < distances[best]:
            antibodies[best] = clone

# Classification
def classify(test):

    distances = np.linalg.norm(antibodies - test, axis=1)

    return Y[np.argmin(distances)]

# Test samples
tests = np.array([
    [14.8, 1.1],
    [11.5, 2.1],
    [8.7, 3.2]
])

# Predictions
for t in tests:
    print(t, "->", classify(t))