import time
startTimer = True

StartNs = time.perf_counter_ns()
if startTimer:
    testNs = time.perf_counter_ns()
EndNs = time.perf_counter_ns()

result = EndNs - StartNs
print(result)