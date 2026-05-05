# Student Grades MapReduce - Reducer
# Input: name\tmarks
# Output: name\tgrade

import sys

def get_grade(marks):
    marks = int(marks)

    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    name, marks = line.split("\t")

    grade = get_grade(marks)

    print(f"{name}\t{grade}")