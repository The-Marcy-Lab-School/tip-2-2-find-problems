prices = [5, 7, 6, 8]

for i in range(len(prices)):
    if prices[i] < prices[i - 1]:
        print("lower than the day before:", i)

for i in range(len(prices)):
    if prices[i] > prices[i + 1]:
        print("higher than the day after:", i)


# A: Fill in the table without running anything, then check in the REPL.
#    expression                      value       type
#    prices[0 - 1]
#    prices[0] < prices[0 - 1]
#    list(range(1, len(prices)))
#    list(range(len(prices) - 1))

# B: The first loop says index 0 is lower than the day before. There is no day before index 0.
#    Why did Python compare it anyway?


# C: Run these in the REPL.
# >>> prices = [5, 7, 6, 8]
# >>> prices[-1]
# >>> prices[4]
# >>> list(range(1, 4))
# >>> list(range(3))

# Rule:
