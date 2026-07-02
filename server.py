import socket
import threading
from cryptography.fernet import Fernet
PRE_SHARED_KEY = b'c2VjcmV0a2V5c2VjcmV0a2V5c2VjcmV0a2V5MTIzNDU='
cipher_suite = Fernet(PRE_SHARED_KEY)

clients = []

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except:
                clients.remove(client)

def handle_client(client_socket, address):
    print(f"[+] New connection from {address}")
    while True:
        try:
            encrypted_message = client_socket.recv(1024)
            if not encrypted_message:
                break
            decrypted_message = cipher_suite.decrypt(encrypted_message).decode('utf-8')
            print(f"Encrypted traffic received: {encrypted_message}")
            print(f"Decrypted log: {decrypted_message}")
            
            broadcast(encrypted_message, client_socket)
        except:
            break
            
    if client_socket in clients:
        clients.remove(client_socket)
    client_socket.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('127.0.0.1', 5555))
    server.listen(5)
    print("[*] Server is ON and waiting for clients on port 5555...")
    
    while True:
        client_socket, address = server.accept()
        clients.append(client_socket)
        thread = threading.Thread(target=handle_client, args=(client_socket, address))
        thread.start()

if __name__ == "__main__":
    main()