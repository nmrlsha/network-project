import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 54321))

server.listen(5)
print("Server is listening on port 5000...")

while True:
    try:

        client, addr = server.accept()

        print(client.recv(1024).decode().upper())
        client.send('Hello from server'.encode())

        #exception handling
    except ConnectionError:
        print("Connection error occurred. Server is not running")
    else:
        print("Connection established with")
    finally:
        print("Execution completed.")

