prices = [5, 7, 6, 8]


# Modify 1: give back the position of the first price lower than the day before, or -1 → first_drop(prices) gives 2
def first_drop(prices):
    pass


print(first_drop(prices))  # → 2
print(first_drop([1, 2]))  # → -1


# Modify 2 (extra): give back the position of the first price higher than both neighbors, or -1 → first_peak(prices) gives 1
def first_peak(prices):
    pass


print(first_peak(prices))  # → 1
print(first_peak([1, 2, 3]))  # → -1


# Modify 3 (extra): count every price lower than the day before → count_drops([5, 7, 6, 8, 4]) gives 2
def count_drops(prices):
    pass


print(count_drops([5, 7, 6, 8, 4]))  # → 2
