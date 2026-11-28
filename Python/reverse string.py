from time import monotonic_ns

Original = "abcdefghijklmnopqrstuvwxy"
Length = len(Original)
Reversed = [""] * Length

start = monotonic_ns()

for i in range(Length):
    Reversed[i] = Original[Length - 1 - i]



end = monotonic_ns()

print(Reversed)
print(end - start)
