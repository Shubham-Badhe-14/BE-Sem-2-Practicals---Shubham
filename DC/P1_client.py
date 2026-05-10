# Distributed application using RPC for remote computation where client submits an integer value to the server
# and server calculates the factorial and returns the result to the client program.


# client.py

import xmlrpc.client

# Connect to server
client = xmlrpc.client.ServerProxy("http://localhost:8000/")

n = int(input("Enter Number: "))

# Remote Procedure Call
result = client.factorial(n)

print("Factorial =", result)