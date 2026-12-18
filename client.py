import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)



try:
    client.connect(('127.0.0.1', 5000))
    message = input("Enter your name: ")
    print(message)
    client.send(message.encode())
    print(client.recv(1024).decode())
        
except ConnectionRefusedError:
        print("Connection error occurred. Server is not running")

finally:
        client.close()
