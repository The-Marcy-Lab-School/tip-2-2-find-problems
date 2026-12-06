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


# A: Fill in the table without running anything, then check in the REPL.
#    expression                      value       type
#    waits[0] < 5
#    waits[1] < 5
#    first_short_wait(waits)
#    short_wait_flag(waits)

# B: Why did the two functions give back different waits?


# C: Run this file. Each function now prints every wait it checks.
def first_short_wait_loud(waits):
    for w in waits:
        print("checking", w)
        if w < 5:
            return w
    return None


def short_wait_flag_loud(waits):
    found = None
    for w in waits:
        print("checking", w)
        if w < 5:
            found = w
    return found


print(first_short_wait_loud(waits))
print(short_wait_flag_loud(waits))

# How many waits did each function check?


# Rule:
