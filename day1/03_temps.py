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


# Modify 1: fix first_nice_day_else so it finds the 74 → first_nice_day_else(temps) gives 74
print(first_nice_day_else(temps))  # → 74
print(first_nice_day_else([65, 68]))  # → None


# Modify 2 (extra): give back the first day warmer than 75, or None → first_hot_day(temps) gives 78
def first_hot_day(temps):
    pass


print(first_hot_day(temps))  # → 78
print(first_hot_day([65, 74]))  # → None


# Modify 3 (extra): give back the position of the first nice day, or -1 → first_nice_index(temps) gives 1
def first_nice_index(temps):
    pass


print(first_nice_index(temps))  # → 1
print(first_nice_index([65, 68]))  # → -1
