# Student Grades MapReduce - Mapper
# Input: name,marks
# Output: name\tmarks


# Command:
# cat input_4.txt | python mapper_4.py | sort | python reducer_4.py

import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    name, marks = line.split(",")

    # Emit intermediate key-value pair
    print(f"{name}\t{marks}")