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


# Modify 1: give back the first wait over 10 → first_long_wait(waits) gives 12
def first_long_wait(waits):
    pass


print(first_long_wait(waits))  # → 12


# Modify 2 (extra): give back the last short wait → last_short_wait(waits) gives 3
def last_short_wait(waits):
    pass


print(last_short_wait(waits))  # → 3


# Modify 3 (extra): give back the position of the first short wait → first_short_index(waits) gives 1
def first_short_index(waits):
    pass


print(first_short_index(waits))  # → 1
