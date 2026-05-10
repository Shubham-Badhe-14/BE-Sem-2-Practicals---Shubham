#server

import Pyro5.api

# Function
@Pyro5.api.expose
def concatenate(a, b):
    return a + b

# Create server
daemon = Pyro5.api.Daemon()

# Register function directly
uri = daemon.register(concatenate)

print("Server Started...")
print(uri)

# Run server
daemon.requestLoop()