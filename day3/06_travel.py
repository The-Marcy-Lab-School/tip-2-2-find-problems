"""
Problem: cheapest_after(flights, hour)
A travel app stores each flight as a dictionary with its departure hour (0 to 23) and its price. Give back the lowest price of the flights that leave at or after the given hour, or None if no flight does.

Examples:
cheapest_after([{"hour": 7, "price": 120}, {"hour": 13, "price": 180}, {"hour": 18, "price": 150}], 12) → 150
cheapest_after([{"hour": 7, "price": 120}, {"hour": 13, "price": 180}, {"hour": 18, "price": 150}], 6) → 120
cheapest_after([{"hour": 7, "price": 120}], 20) → None

Student Notes:
inputs:
output:
edge cases:
my examples:
labels:
starting value:
condition:
stop early:
if nothing matches:
wrinkle:

Algorithm:
1.
"""


def cheapest_after(flights, hour):
    pass


print(cheapest_after([{"hour": 7, "price": 120}, {"hour": 13, "price": 180}, {"hour": 18, "price": 150}], 12))  # → 150
print(cheapest_after([{"hour": 7, "price": 120}, {"hour": 13, "price": 180}, {"hour": 18, "price": 150}], 6))  # → 120
print(cheapest_after([{"hour": 7, "price": 120}], 20))  # → None
