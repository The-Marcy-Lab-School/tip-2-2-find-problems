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


# A: Fill in the table without running anything, then check in the REPL.
#    expression                          value       type
#    temps[0] >= 72
#    first_nice_day(temps)
#    nice_day_flag(temps)
#    first_nice_day_else(temps)
#    first_nice_day([65, 68])
#    first_nice_index(temps)
#    first_nice_index([65, 68])

# B: 1. Why did first_nice_day and nice_day_flag give back different days?
#    2. 74 is in the list. Why did first_nice_day_else give back None?
#    3. first_nice_day gives back None when there's no nice day, but first_nice_index gives back -1.
#       Why might a function that gives back a position use -1 instead of None?


# C: Run this file. Each function now prints every temperature it checks.
def first_nice_day_loud(temps):
    for t in temps:
        print("checking", t)
        if t >= 72:
            return t
    return None


def nice_day_flag_loud(temps):
    found = None
    for t in temps:
        print("checking", t)
        if t >= 72:
            found = t
    return found


def first_nice_day_else_loud(temps):
    for t in temps:
        print("checking", t)
        if t >= 72:
            return t
        else:
            return None


print(first_nice_day_loud(temps))
print(nice_day_flag_loud(temps))
print(first_nice_day_else_loud(temps))

# How many temperatures did each function check?


# Rule:
