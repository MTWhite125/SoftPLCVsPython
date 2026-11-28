import time

StartNs = time.perf_counter_ns()
testNs = time.perf_counter_ns()
EndNs = time.perf_counter_ns()

result = EndNs - StartNs
print(result)