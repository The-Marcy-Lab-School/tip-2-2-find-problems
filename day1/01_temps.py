# A weather app shows this week's highs in °F. A nice day is 72°F or warmer.
# Four engineers each wrote a function to find a nice day.
# Predict each print before you run the file.

temps = [65, 74, 68, 78]


def first_nice_day(temps):
    for t in temps:
        if t >= 72:
            return t
    return None


def nice_day_flag(temps):
    found = None
    for t in temps:
        if t >= 72:
            found = t
    return found


def first_nice_day_else(temps):
    for t in temps:
        if t >= 72:
            return t
        else:
            return None


def first_nice_index(temps):
    for i in range(len(temps)):
        if temps[i] >= 72:
            return i
    return -1


print(first_nice_day(temps))
# Prediction:
# Actual:

print(nice_day_flag(temps))
# Prediction:
# Actual:

print(first_nice_day_else(temps))
# Prediction:
# Actual:

print(first_nice_day([65, 68]))
# Prediction:
# Actual:

print(first_nice_index(temps))
# Prediction:
# Actual:

print(first_nice_index([65, 68]))
# Prediction:
# Actual:
