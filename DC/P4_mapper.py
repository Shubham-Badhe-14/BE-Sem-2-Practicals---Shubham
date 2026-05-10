# mapper.py

# MapReduce - Find Hottest/Coolest Year

# Cmd to run : python P4_mapper.py | sort | python P4_reducer.py

weather = """
2018 35
2019 42
2020 30
"""

for line in weather.strip().split("\n"):

    year, temp = line.split()

    print(f"{year}\t{temp}")