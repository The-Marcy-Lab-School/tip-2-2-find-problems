# A weather app shows this week's highs in °F. A nice day is 72°F or warmer.
# Three engineers each wrote a function to find a nice day.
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
