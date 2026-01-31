import socket
import threading
from config import HOST, PORT, BUFFER_SIZE

def receive_messages(client):
    while True:
        try:
            message = client.recv(BUFFER_SIZE).decode()
            print(message)
        except:
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    username = input("Enter your username: ")
    client.sendall(username.encode())

    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.start()

    while True:
        message = input()
        if message.lower() == "/quit":
            break
        client.sendall(message.encode())

    client.close()

if __name__ == "__main__":
    start_client()
