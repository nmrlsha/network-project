import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 5000))

server.listen(5)
print("Server is listening on port 5000...")

while True:
    try:

        client, addr = server.accept()
        message_from_client = client.recv(1024).decode().upper()
        print(f"Received from client: {message_from_client}")
        client.send(message_from_client.encode())

        #exception handling
    except ConnectionError:
        print("Connection error occurred. Server is not running")
    else:
        print("Connection established")
    finally:
        print("Execution completed.")

