# Distributed application using RMI for remote computation here client submits two strings to the server
# Server returns the concatenation of the given strings.


# client.py

import Pyro5.api

# Paste URI from server
uri = input("Enter URI: ")

# Connect to server
client = Pyro5.api.Proxy(uri)

a = input("Enter First String: ")
b = input("Enter Second String: ")

# Remote call
result = client(a, b)

print("Concatenated String =", result)