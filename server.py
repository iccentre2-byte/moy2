import socket
import threading
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher_suite = Fernet(key)

def handle_client(client_socket):
    try:
        while True:
            encrypted_data = client_socket.recv(4096)
            if not encrypted_data:
                break
            decrypted_data = cipher_suite.decrypt(encrypted_data)
            print(f"Received: {decrypted_data.decode()}")
            response = cipher_suite.encrypt(b"Hello from VPN Server!")
            client_socket.send(response)
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 443))  # Используем порт 443 для Render
    server.listen(5)
    print("Server started on port 443")
    while True:
        client_sock, addr = server.accept()
        print(f"Connection from {addr}")
        client_handler = threading.Thread(target=handle_client, args=(client_sock,))
        client_handler.start()

if __name__ == "__main__":
    print(f"Encryption key: {key.decode()}")
    start_server()