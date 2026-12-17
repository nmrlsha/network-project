import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)



try:
    client.connect(('127.0.0.1', 54321))
    client.send('Hello from client!'.encode())
    print(client.recv(1024).decode())
        
except ConnectionRefusedError:
        print("Connection error occurred. Server is not running")

finally:
        client.close()
