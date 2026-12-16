"""Simulated device that sends readings to Azure IoT Hub every 5 s (connectivity prototype).

Set IOTHUB_DEVICE_CONNECTION_STRING before running. The values are placeholders
(random "temperature" and "humidity") used to test the pipeline, not pump data.
"""
import os
import time
import random
from azure.iot.device import IoTHubDeviceClient, Message
from azure.iot.device.common.transport_exceptions import ConnectionDroppedError

# Device connection string from Azure IoT Hub, read from the environment so no key is stored in code
CONNECTION_STRING = os.environ["IOTHUB_DEVICE_CONNECTION_STRING"]

def iothub_client_init():
    client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)
    return client

def simulate_sensor_data():
    while True:
        try:
            client = iothub_client_init()
            print("Sending simulated sensor data to IoT Hub...")
            while True:
                # Simulate sensor data
                temperature = random.uniform(20.0, 30.0)
                humidity = random.uniform(30.0, 60.0)
                # Create message in JSON format
                message = Message(f'{{"temperature": {temperature}, "humidity": {humidity}}}')
                # Send message
                client.send_message(message)
                print(f'Sent message: {message}')
                time.sleep(5)  # Send data every 5 seconds
        except ConnectionDroppedError as e:
            print(f"Connection dropped: {e}. Reconnecting...")
            time.sleep(10)  # Wait before reconnecting
        except Exception as e:
            print(f"Unexpected error: {e}")
            break

if __name__ == '__main__':
    simulate_sensor_data()
