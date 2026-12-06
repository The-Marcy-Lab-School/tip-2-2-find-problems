# A sign-up sheet where some people typed their name with a capital.
# Predict each print before you run the file.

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


print(first_capital_index(names))
# Prediction:
# Actual:

print(first_capital(names))
# Prediction:
# Actual:

print(has_capital(names))
# Prediction:
# Actual:

print(first_capital_index(["sam", "lee"]))
# Prediction:
# Actual:

print(names[first_capital_index(["sam", "lee"])])
# Prediction:
# Actual:
