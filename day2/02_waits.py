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


# A: Trace first_short_wait_else([12, 4, 9]) without running anything.
#    w        w < 5        which line runs next
#
#
#

# B: Why did first_short_wait_else miss the 4?


# C: Run these lines.
def no_return(waits):
    for w in waits:
        if w < 5:
            return w


print(no_return([12, 9]))
print(None == 0)
print(type(None))
print(bool(None))

# What does a function give back when it reaches the end without a return?


# Rule:
