import asyncio
import time
from pymodbus.client import AsyncModbusSerialClient

async def benchmark():
    client = AsyncModbusSerialClient(
        port="COM6",
        baudrate=9600,
        timeout=0.1,
        retries=0
    )

    await client.connect()

    started = False
    finished = False
    request_failed = False
    error_code = 0
    XYMD02_TempRaw = 0

    if client.connected and not started:
        start_ns = time.perf_counter_ns()
        started = True

    if started and not finished:
        result = await client.read_input_registers(
            address=1,
            count=1,
            device_id=123
        )

    if not finished:
        if not result.isError():
            end_ns = time.perf_counter_ns()
            XYMD02_TempRaw = result.registers[0]
            elapsed_ns = end_ns - start_ns
            print(elapsed_ns)
            finished = True

        else:
            end_ns = time.perf_counter_ns()
            elapsed_ns = end_ns - start_ns
            error_code = result.exception_code
            request_failed = True
            finished = True

    client.close()

asyncio.run(benchmark())