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


# Modify 1: fix first_short_wait_else so it finds the 4 → first_short_wait_else([12, 4, 9]) gives 4
print(first_short_wait_else([12, 4, 9]))  # → 4
print(first_short_wait_else([12, 9]))  # → None


# Modify 2 (extra): give back the position of the first short wait, or -1 → first_short_index([12, 9]) gives -1
def first_short_index(waits):
    pass


print(first_short_index([12, 4, 9]))  # → 1
print(first_short_index([12, 9]))  # → -1


# Modify 3 (extra): take the limit as a second input → first_under([12, 4, 9], 10) gives 4
def first_under(waits, limit):
    pass


print(first_under([12, 4, 9], 10))  # → 4
print(first_under([12], 10))  # → None
