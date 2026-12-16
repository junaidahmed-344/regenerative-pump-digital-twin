import random
import socket
import struct
import time
import sys

# Define host and port where the DataConnector socket is listening 
host = '127.0.0.1'
port = int(5010)
comm_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connects to the socket
try:
    comm_socket.connect((host, port))
except ConnectionRefusedError:
    print('Could not find socket to connect. Make sure the simulation is in the Initialize state, and that the localhost and port number are correct')
    sys.exit(-1)

# Starts to send data to Twin Builder
for i in range(40):
    val1, val2 = random.random(), random.random()
    print('Sent to Twin Builder: {},{}'.format(val1, val2))

    # Data sent through the socket needs to be in binary format
    # '!dd' format indicates that 2 double-values will be packed into binary form using network byte order
    packet = struct.pack('!dd', val1, val2)
    try:
        comm_socket.sendall(packet)
        # '24' indicates that three 8-byte values will return from the simulation
        packet = comm_socket.recv(24)
    except ConnectionAbortedError as e:
        print('Data socket connection lost. Shutting down...')
        sys.exit(-1)

    # Verify the size of the received packet
    if len(packet) != 24:
        print(f"Unexpected packet size: {len(packet)} bytes. Expected 24 bytes.")
        continue
    
    sim_data = struct.unpack('!ddd', packet)
    print('Received from Twin Builder: {}'.format(sim_data))
    time.sleep(1)

comm_socket.close()
