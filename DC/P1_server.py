# server.py

from xmlrpc.server import SimpleXMLRPCServer
import math

# Factorial function
def factorial(n):
    return math.factorial(n)

# Create server
server = SimpleXMLRPCServer(("localhost", 8000))

print("Server Started...")

# Register function
server.register_function(factorial, "factorial")

# Run server
server.serve_forever()