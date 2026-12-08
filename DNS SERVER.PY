import socket

# Create a TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Bind socket to address
server_socket.bind((HOST, PORT))

# Listen for client connections
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:

    # Accept client connection
    client_socket, address = server_socket.accept()

    print("Connected to:", address)

    # Receive domain name from client
    domain = client_socket.recv(1024).decode()

    print("Received domain:", domain)

    try:
        # Resolve domain name into IP address
        ip_address = socket.gethostbyname(domain)

    except socket.gaierror:
        ip_address = "Domain name not found"

    # Send IP address to client
    client_socket.send(ip_address.encode())

    print("IP Address:", ip_address)
# Close client connection
    client_socket.close()
    #client program:
FileName: client_socket

import socket

# Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Connect to DNS server
client_socket.connect((HOST, PORT))

# Get domain name from user
domain = input("Enter domain name: ")

# Send domain name to server
client_socket.send(domain.encode())

# Receive IP address from server
ip_address = client_socket.recv(1024).decode()

# Display IP address
print("IP Address:", ip_address)

# Close client connection
client_socket.close()
