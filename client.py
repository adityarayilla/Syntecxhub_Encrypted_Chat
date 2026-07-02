import socket
import threading
import sys
from cryptography.fernet import Fernet
PRE_SHARED_KEY = b'c2VjcmV0a2V5c2VjcmV0a2V5c2VjcmV0a2V5MTIzNDU='
cipher_suite = Fernet(PRE_SHARED_KEY)

def receive_messages(client_socket):
    while True:
        try:
            encrypted_message = client_socket.recv(1024)
            if not encrypted_message:
                break
            decrypted_message = cipher_suite.decrypt(encrypted_message).decode('utf-8')
            print(f"\n{decrypted_message}")
        except:
            print("\n[!] Disconnected from server.")
            client_socket.close()
            break

def main():
    username = input("Enter your chat username: ")
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client.connect(('127.0.0.1', 5555))
        print("[+] Connected securely! Start typing messages.")
    except:
        print("[!] Connection failed. Did you start the server first?")
        sys.exit()

    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.start()

    while True:
        message = input("")
        full_message = f"[{username}]: {message}"
        encrypted_message = cipher_suite.encrypt(full_message.encode('utf-8'))
        client.send(encrypted_message)

if __name__ == "__main__":
    main()