import socket

def tcp_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', 12345))  # Listen on all available interfaces
    server_socket.listen(5)
    print("TCP Server Listening...")

    while True:
        client_socket, addr = server_socket.accept()
        data = client_socket.recv(1024)
        if data:
            print(f'Received data: {data.decode("utf-8")}')
            process_and_forward_to_twin_builder(data)
        client_socket.close()

def process_and_forward_to_twin_builder(data):
    # Implement the logic to forward data to Twin Builder
    pass

if __name__ == '__main__':
    tcp_server()
