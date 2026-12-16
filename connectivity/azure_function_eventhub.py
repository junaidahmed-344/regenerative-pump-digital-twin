"""Azure Function: Event Hub trigger on the IoT Hub built-in endpoint, forwarding each message over TCP/IP."""
import azure.functions as func
import logging
import socket

# Define the TCP/IP server address and port
TCP_IP = '127.0.0.1'  # Change to the IP address of your TCP server
TCP_PORT = 12345      # Change to the port number of your TCP server

# Initialize the FunctionApp
app = func.FunctionApp()

# Function to send data to the TCP/IP server
def send_to_tcp_server(data):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((TCP_IP, TCP_PORT))
            s.sendall(data.encode('utf-8'))
            logging.info(f"Sent data to TCP server: {data}")
    except Exception as e:
        logging.error(f"Failed to send data to TCP server: {e}")

# Event Hub trigger function to process IoT Hub events.
# IOTHUB_EVENTS_CONNECTION is the name of the Function App setting that holds the
# IoT Hub Event Hub-compatible connection string (kept out of the code).
@app.event_hub_message_trigger(arg_name="azeventhub", event_hub_name="messages",
                               connection="IOTHUB_EVENTS_CONNECTION")
def eventhub_triggerfunction(azeventhub: func.EventHubEvent):
    for event in azeventhub:
        data = event.get_body().decode('utf-8')
        logging.info(f'Python EventHub trigger processed an event: {data}')
        send_to_tcp_server(data)
