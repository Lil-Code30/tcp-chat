import socket 
import threading
from config import HOST, PORT, BUFFER_SIZE

clients = []

def broadcast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            client.sendall(message)

def handle_client(conn, addr):
    print(f"{addr} connected")
    
    username = conn.recv(BUFFER_SIZE).decode()
    broadcast(f"{username} joined the chat\n".encode(), conn)
    
    while True:
        try:
            message = conn.recv(BUFFER_SIZE)
            if not message:
                break
            broadcast(f"{username}: ".encode() + message, conn)
        except:
            break
    
    print(f" {addr} disconnected")
    clients.remove(conn)
    broadcast(f"{username} left the chat\n".encode(), conn)
    conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    
    print(f"Server running on {HOST}:{PORT}")
    
    while True:
        conn, addr = server.accept()
        clients.append(conn)
        
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        
if __name__ == "__main__":
    start_server()