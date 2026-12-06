"""
Problem: first_long_gap(times)
A bus app lists arrival times in order, written as "hour:minutes". Give back the first time that comes more than 30 minutes after the time before it, or None if no gap is that long.

Examples:
first_long_gap(["9:00", "9:20", "10:30", "10:45"]) → '10:30'
first_long_gap(["9:00", "9:30"]) → None
first_long_gap(["8:50", "9:40"]) → '9:40'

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


def first_long_gap(times):
    pass


print(first_long_gap(["9:00", "9:20", "10:30", "10:45"]))  # → 10:30
print(first_long_gap(["9:00", "9:30"]))  # → None
print(first_long_gap(["8:50", "9:40"]))  # → 9:40
