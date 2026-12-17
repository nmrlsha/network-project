import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('192.168.1.1', 5000))

client.send(b'Hello from client!')
print(client.recv(1024).decode())