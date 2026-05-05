# Word Frequency MapReduce - Mapper
# Input: text stream from stdin
# Output: word\t1

#Run Cmd : cat input_2.txt | python mapper_2.py hello | sort | python reducer_2.py

import sys

target_word = sys.argv[1].lower()

for line in sys.stdin:
    words = line.lower().split()
    
    for word in words:
        print(f"{word}\t1")