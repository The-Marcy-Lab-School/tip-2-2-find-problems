names = ["sam", "Ana", "lee", "Bo"]


def first_capital_index(names):
    for i in range(len(names)):
        if names[i][0].isupper():
            return i
    return -1


def first_capital(names):
    for name in names:
        if name[0].isupper():
            return name
    return None


def has_capital(names):
    for name in names:
        if name[0].isupper():
            return True
    return False


# A: Fill in the table without running anything, then check in the REPL.
#    expression                                  value       type
#    names[1][0]
#    names[1][0].isupper()
#    first_capital_index(["sam", "lee"])
#    names[-1]

# B: Neither "sam" nor "lee" starts with a capital. Why did the last print show Bo?


# C: Run these in the REPL.
# >>> names = ["sam", "Ana", "lee", "Bo"]
# >>> names[-1]
# >>> -1 in range(len(names))
# >>> names[None]

# Rule:
