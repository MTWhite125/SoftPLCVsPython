from time import monotonic_ns
import math
Values = [125, 340, 210, 580, 160, 420, 290, 110, 510, 375]
start = monotonic_ns()
for Pass in range(1, 10):
    for J in range(10 - Pass):
        if Values[J] > Values[J + 1]:
            Temp = Values[J]
            Values[J] = Values[J + 1]
            Values[J + 1] = Temp
end = monotonic_ns()
print(end - start)
