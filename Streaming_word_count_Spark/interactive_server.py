import socket
import sys

HOST = 'localhost'
PORT = 9999

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"Listening on {HOST}:{PORT}...")
        print("Waiting for Spark to connect...")
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            print("Type messages and press Enter to send to Spark. Type 'exit' to quit.")
            try:
                while True:
                    message = input("> ")
                    if message.strip().lower() == 'exit':
                        break
                    conn.sendall((message + "\n").encode('utf-8'))
            except BrokenPipeError:
                print("Client disconnected")
            except KeyboardInterrupt:
                print("\nServer stopping...")

if __name__ == "__main__":
    start_server()
