# Servers
servers = ["S1", "S2", "S3"]

# Requests
requests = [1, 2, 3, 4, 5]

# Round Robin
print("Round Robin")

for i, req in enumerate(requests):

    print(f"Request {req} -> {servers[i % 3]}")

print()

# Least Connections
print("Least Connections")

load = {
    "S1": 2,
    "S2": 0,
    "S3": 1
}

for req in requests:

    server = min(load, key=load.get)

    print(f"Request {req} -> {server}")

    load[server] += 1