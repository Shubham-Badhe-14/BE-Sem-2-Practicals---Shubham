# reducer.py

# MapReduce - Find hottest/coolest year

import sys

year_temp = {}

for line in sys.stdin:

    year, temp = line.strip().split("\t")

    year_temp[year] = int(temp)

hot = max(year_temp, key=year_temp.get)
cold = min(year_temp, key=year_temp.get)

print("Hottest Year =", hot)
print("Coolest Year =", cold)