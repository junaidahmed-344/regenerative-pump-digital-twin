"""Receive messages from Azure IoT Hub and forward two values to the Twin Builder Data Connector.

The Data Connector socket must be open (simulation in the Initialize state) on
host/port below. Each message sends two doubles ('!dd') and reads back three ('!ddd').
Set IOTHUB_DEVICE_CONNECTION_STRING before running. The prototype used placeholder
"temperature"/"humidity" fields; for the pump these would be the sensor readings.
"""
import json
import os
import socket
import struct
import time
import sys
import logging
from azure.iot.device import IoTHubDeviceClient, exceptions

# Configure logging
logging.basicConfig(level=logging.INFO)

# Define host and port where the DataConnector socket is listening
host = '127.0.0.1'
port = 8883
comm_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the socket
try:
    comm_socket.connect((host, port))
except ConnectionRefusedError:
    logging.error('Could not find socket to connect. Make sure the simulation is in the Initialize state, and that the localhost and port number are correct')
    sys.exit(-1)

# Azure IoT Hub connection string
CONNECTION_STRING = os.environ["IOTHUB_DEVICE_CONNECTION_STRING"]

# Create an IoT Hub client
client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)

def message_handler(message):
    logging.info("Received message:")
    for prop in vars(message).items():
        logging.info("    {}".format(prop))

    # message.data is bytes holding JSON such as {"temperature": 25.1, "humidity": 41.7}
    # (the original read it with message.data.get(), which fails on bytes)
    try:
        data = json.loads(message.data.decode('utf-8'))
        val1 = round(float(data.get('temperature')), 3)
        val2 = round(float(data.get('humidity')), 3)
    except Exception as e:
        logging.error(f"Error parsing message data: {e}")
        return

    # Send data to Twin Builder
    send_to_twin_builder(val1, val2)

def send_to_twin_builder(val1, val2):
    logging.info('Sent to Twin Builder: {},{}'.format(val1, val2))

    # Data sent through the socket needs to be in binary format
    packet = struct.pack('!dd', val1, val2)
    try:
        comm_socket.sendall(packet)
        packet = comm_socket.recv(24)
    except ConnectionAbortedError as e:
        logging.error('Data socket connection lost. Shutting down...')
        sys.exit(-1)

    if len(packet) != 24:
        logging.warning(f"Unexpected packet size: {len(packet)} bytes. Expected 24 bytes.")
        return

    sim_data = struct.unpack('!ddd', packet)
    logging.info('Received from Twin Builder: {}'.format(sim_data))
    time.sleep(1)

# Set the message handler on the client
client.on_message_received = message_handler

def reconnect_client():
    global client
    logging.info("Attempting to reconnect to IoT Hub...")
    client.shutdown()
    client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)
    client.on_message_received = message_handler

try:
    while True:
        try:
            time.sleep(1)
        except exceptions.ConnectionDroppedError as e:
            logging.error("Connection dropped: ", e)
            reconnect_client()
except KeyboardInterrupt:
    logging.info("Stopped by user")
finally:
    client.shutdown()
    comm_socket.close()
