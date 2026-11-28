import time
from pymodbus.client import ModbusSerialClient

client = ModbusSerialClient(port="COM6", baudrate=9600)
client.connect()

testFinished = False
timingStarted = False
XYMD02_TempRaw = 0

while not testFinished:
    if not timingStarted:
        StartNs = time.perf_counter_ns()
        timingStarted = True
  
    result = client.read_input_registers(
        address=1,
        count=1,
        device_id=123
    )

    if not result.isError():
        XYMD02_TempRaw = result.registers[0]

    if XYMD02_TempRaw != 0:
        EndNs = time.perf_counter_ns()
        ElapsedNs = EndNs - StartNs
        testFinished = True


print(ElapsedNs)

client.close()