# Two ways to look for a wait under 5 minutes, with None when there isn't one.
# Predict each print before you run the file.

def first_short_wait_else(waits):
    for w in waits:
        if w < 5:
            return w
        else:
            return None


def first_short_wait(waits):
    for w in waits:
        if w < 5:
            return w
    return None


print(first_short_wait_else([12, 4, 9]))
# Prediction:
# Actual:

print(first_short_wait([12, 4, 9]))
# Prediction:
# Actual:

print(first_short_wait_else([3, 12]))
# Prediction:
# Actual:

print(first_short_wait([12, 9]))
# Prediction:
# Actual:
