# The price of a bag of coffee on four days in a row.
# Predict everything this file prints before you run it.

prices = [5, 7, 6, 8]

for i in range(len(prices)):
    if prices[i] < prices[i - 1]:
        print("lower than the day before:", i)

for i in range(len(prices)):
    if prices[i] > prices[i + 1]:
        print("higher than the day after:", i)

# Prediction:
# Actual:
