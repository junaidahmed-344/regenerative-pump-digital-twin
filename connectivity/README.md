# Cloud connectivity prototype (Azure IoT Hub → Twin Builder)

The thesis plans to stream the rig's sensor readings through **Azure IoT Hub** into the twin,
and the poster mentions setting the pump speed from the cloud (1200 to 2300 rpm). These
scripts are the prototype of that link. They were tested with **placeholder values**
(random "temperature" and "humidity"), not with pump data; the results in the thesis use the
recorded CSV series in [`data/twin_inputs/`](../data/twin_inputs).

```
device / virtual_sensor.py ──MQTT──► Azure IoT Hub ──Event Hub endpoint──► azure_function_eventhub.py
                                                                               │ TCP/IP
                                                                               ▼
              iothub_to_twin_builder.py ◄── IoT Hub messages        tcp_server.py
                       │ socket, 2 doubles in / 3 doubles out
                       ▼
          Twin Builder Data Connector (simulation in Initialize state)
```

| File | Role |
|---|---|
| `data_connector_demo.py` | Minimal test of the Twin Builder **Data Connector**: connects to `127.0.0.1:5010`, sends 40 pairs of random doubles (`'!dd'`) and reads back three doubles (`'!ddd'`) each step. Needs no Azure account. |
| `virtual_sensor.py` | Simulated IoT device that sends a JSON message to IoT Hub every 5 s. |
| `iothub_to_twin_builder.py` | Receives IoT Hub messages and forwards two values to the Data Connector socket. |
| `azure_function_eventhub.py` | Azure Function with an Event Hub trigger on the IoT Hub built-in endpoint; forwards each message over TCP/IP. |
| `tcp_server.py` | TCP server that receives those messages; forwarding to Twin Builder is left as a stub. |

## Running

```bash
python -m pip install -r connectivity/requirements.txt
export IOTHUB_DEVICE_CONNECTION_STRING="<device connection string from the Azure portal>"
python connectivity/virtual_sensor.py
```

For the Azure Function, set an app setting named `IOTHUB_EVENTS_CONNECTION` to the IoT Hub's
Event Hub-compatible connection string.

## Changes from the Drive copies

- The original scripts had Azure IoT Hub connection strings with access keys written into the
  code. They are removed here and read from environment variables instead.
- `iothub_to_twin_builder.py` (was `client.py`) now parses the message as JSON; the original
  called `.get()` on the raw bytes.
- Near-duplicate variants (`newcode.py`, `import_socket.py`, `import_random.py`,
  `tcpserver.py`, `function_app.py`) were left out; the files above cover the same steps.
