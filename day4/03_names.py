names = ["sam", "Ana", "lee", "Bo"]


# Modify 1: give back whether every name starts with a capital → all_capitalized(names) gives False
def all_capitalized(names):
    pass


print(all_capitalized(names))  # → False
print(all_capitalized(["Ana", "Bo"]))  # → True


# Modify 2 (extra): give back the first capitalized name in lowercase, or None → first_capital_lower(names) gives 'ana'
def first_capital_lower(names):
    pass


print(first_capital_lower(names))  # → ana


# Modify 3 (extra): give back the name right after the first capitalized one, or None → next_after_capital(names) gives 'lee'
def next_after_capital(names):
    pass


print(next_after_capital(names))  # → lee
print(next_after_capital(["sam", "Bo"]))  # → None
