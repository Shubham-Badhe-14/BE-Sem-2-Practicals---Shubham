# Word Frequency MapReduce - Reducer
# Input: word\t1 from mapper
# Output: word\tcount

import sys

count = 0
current_word = None

for line in sys.stdin:
    word, value = line.strip().split("\t")
    value = int(value)

    if current_word == word:
        count += value
    else:
        if current_word:
            print(f"{current_word}\t{count}")
        current_word = word
        count = value

if current_word:
    print(f"{current_word}\t{count}")
