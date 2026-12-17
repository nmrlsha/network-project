import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 5000))

server.listen(5)
print("Server is listening on port 5000...")

while True:
    client, addr = server.accept()
    print(client.recv(1024).decode())
    client.send(b'Hello from server!')
