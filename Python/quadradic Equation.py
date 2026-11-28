from time import monotonic_ns
import math

a = 300
b = 255
c = 35

start = monotonic_ns()

root1 = ((-b) + (math.sqrt((b*b) - (4 * a* c)))) / (2*a)
root2 = ((-b) - (math.sqrt((b*b) - (4 * a* c)))) / (2*a)

end = monotonic_ns()
print(end - start)
