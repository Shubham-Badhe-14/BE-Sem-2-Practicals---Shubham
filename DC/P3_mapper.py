#MapReduce  for: a) Character counting in a given text file. b) Counting no. of occurrences of every word 

# Cmd to run : python P3_mapper.py | sort | python P3_reducer.py


# mapper.py

# MapReduce - Character Count / Word Count

import sys

MODE = "word"

text = """
Hello World
Hello Hadoop
"""

for line in text.strip().split("\n"):

    line = line.lower().strip()

    if MODE == "word":

        for word in line.split():
            print(f"{word}\t1")

    else:

        for ch in line:

            if ch != " ":
                print(f"{ch}\t1")