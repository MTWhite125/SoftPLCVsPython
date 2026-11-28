import asyncio
import time
from pymodbus.client import AsyncModbusSerialClient


async def benchmark():

    # Serial connection
    client = AsyncModbusSerialClient(
        port="COM6",
        baudrate=9600,
        timeout=1,
        retries=0
    )

    await client.connect()

    Started = False
    Finished = False
    RelayOn = False
    RequestFailed = False
    ErrorCode = 0
    Restart = False

    # Start benchmark once connected
    if client.connected and not Started:
        StartNs = time.perf_counter_ns()
        RelayOn = True
        Started = True

    # Asynchronous Modbus RTU write request
    if Started:
        result = await client.write_coil(
            address=0,
            value=RelayOn,
            device_id=1
        )

    # End benchmark
    if not Finished:

        if not result.isError():
            EndNs = time.perf_counter_ns()
            ElapsedNs = EndNs - StartNs
            RelayOn = False
            Finished = True

            print(ElapsedNs)

        else:
            ErrorCode = result.exception_code
            RequestFailed = True
            Finished = True

    # Reset DO0
    await client.write_coil(
        address=0,
        value=False,
        device_id=1
    )

    client.close()


asyncio.run(benchmark())