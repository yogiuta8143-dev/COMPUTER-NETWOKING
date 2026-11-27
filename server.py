import socket

# Create DNS server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Assign IP address and port
server.bind(("127.0.0.1", 5000))

# Start listening for clients
server.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:

    # Accept client connection
    client, address = server.accept()

    print("Connected to:", address)

    # Receive domain name
    domain = client.recv(1024).decode()

    print("Domain received:", domain)

    try:
        # Resolve domain name into IP address
        ip_address = socket.gethostbyname(domain)

    except socket.gaierror:
        ip_address = "Domain not found"

    # Send IP address to client
    client.sendall(ip_address.encode())

    print("IP Address:", ip_address)

    # Close client connection
    client.close()