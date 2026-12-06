# A clinic shows waits in minutes. Both functions look for a wait under 5 minutes.
# Predict each print before you run the file.

waits = [12, 4, 9, 3]


def first_short_wait(waits):
    for w in waits:
        if w < 5:
            return w
    return None


def short_wait_flag(waits):
    found = None
    for w in waits:
        if w < 5:
            found = w
    return found


print(first_short_wait(waits))
# Prediction:
# Actual:

print(short_wait_flag(waits))
# Prediction:
# Actual:
