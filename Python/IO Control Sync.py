import time
from pymodbus.client import ModbusSerialClient

client = ModbusSerialClient(
    port="COM6",
    baudrate=9600,
    bytesize=8,
    parity="N",
    stopbits=1,
    timeout=1,
    retries=0
)

StartTest = True
Finished = False
RelayOn = False
StartNs = 0
EndNs = 0
ElapsedNs = 0

client.connect()

if StartTest and not Finished:
    StartTest = False
    StartNs = time.perf_counter_ns()
    RelayOn = True

    result = client.write_coil(
        address=0,
        value=RelayOn,
        device_id=1
    )

    if not result.isError() and not Finished:
        EndNs = time.perf_counter_ns()
        ElapsedNs = EndNs - StartNs
        Finished = True
        RelayOn = False
#         reset DO
        result = client.write_coil(
            address=0,
            value=RelayOn,
            device_id=1
        )

print(ElapsedNs)

client.close()