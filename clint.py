import socket

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to DNS server
client.connect(("127.0.0.1", 5000))

# Accept domain name from user
domain = input("Enter domain name: ")

# Send domain name to server
client.sendall(domain.encode())

# Receive IP address
ip_address = client.recv(1024).decode()

# Display result
print("Domain Name:", domain)
print("IP Address:", ip_address)

# Close connection
client.close()