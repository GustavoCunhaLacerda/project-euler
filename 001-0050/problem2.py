"""	Even Fibonacci Numbers """
fib = [1, 2]

nextTerm = 3
summ = 2
while nextTerm < 4_000_000:
    fib.append(nextTerm)
    if nextTerm % 2 == 0:
        summ += nextTerm
    nextTerm = fib[-1] + fib[-2]

print(fib)
print(summ)