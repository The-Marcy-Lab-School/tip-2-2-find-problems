"""
Problem: find_phone(contacts, name)
A phone stores each contact as a dictionary with a name and a phone number. Give back the phone number for the name, or "not found" if there is no contact with that name.

Examples:
find_phone([{"name": "Ana", "phone": "555-0101"}, {"name": "Bo", "phone": "555-0199"}], "Bo") → '555-0199'
find_phone([{"name": "Ana", "phone": "555-0101"}, {"name": "Bo", "phone": "555-0199"}], "Lee") → 'not found'
find_phone([], "Ana") → 'not found'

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


def find_phone(contacts, name):
    pass


print(find_phone([{"name": "Ana", "phone": "555-0101"}, {"name": "Bo", "phone": "555-0199"}], "Bo"))  # → 555-0199
print(find_phone([{"name": "Ana", "phone": "555-0101"}, {"name": "Bo", "phone": "555-0199"}], "Lee"))  # → not found
print(find_phone([], "Ana"))  # → not found
