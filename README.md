# Find Problems

## Every day

- **Predict first.** In `01` and `02`, write your prediction in the file before you run anything.
- **Rule slot.** `02` ends with `# Rule:`. Write the rule in your own words when the class stamps it.
- **Notes before code.** In `04`–`06`, fill in every line of Student Notes before you write the function.
- **Extra.** Modify 2 and 3 in `03`, and files marked _extra_, are for when you finish early or for practice outside class.
- **Stuck rule.** After 5 minutes or two different tries, ask for help. Bring the line, your prediction, what actually happened, and what you tried.
- **Check-ins.** ✅ means show an instructor before you move on.

## The labels

These are the four labels from the accumulator problems. On Day 1 you'll add a fifth row.

| Label           | Input items you can find in the output            | Starting value                                                | Update line                                    |
| --------------- | ------------------------------------------------- | ------------------------------------------------------------- | ---------------------------------------------- |
| **filter**      | some of them, unchanged                           | empty: `[]` or `""`                                           | add the item                                   |
| **transform**   | all of them, each changed                         | empty: `[]` or `""`                                           | add the changed item                           |
| **best so far** | exactly one, unchanged                            | the first item                                                | replace the accumulator when an item is better |
| **reduce**      | none, because they were combined into a new value | a value that doesn't change the answer, such as `0` for a sum | combine the item with the accumulator          |
| **find**        |                                                   |                                                               |                                                |

## Student Notes

Same lines as the accumulator problems, plus two new ones:

- **stop early:** can the function give back an answer before it has looked at every item? yes or no, and why
- **if nothing matches:** what the function gives back when no item matches, or "can't happen" if the problem says there is always a match

## Day 1: Find the first match

**Today you'll** find the first item that matches a rule.

- `01_waits.py`
- `02_waits.py` ✅
- `03_waits.py`
- `04_first_cold_day.py` ✅
- `05_first_overdue.py` _extra_
- `06_first_word_with_digit.py` _extra_

## Day 2: When nothing matches

**Today you'll** make a find that still works when no item matches.

- `01_waits.py`
- `02_waits.py` ✅
- `03_waits.py`
- `04_first_vowel.py` ✅
- `05_find_phone.py` _extra_
- `06_first_free_hour.py` _extra_

## Day 3: The item before and the item after

**Today you'll** compare each item with the one before it or after it, from the first item to the last.

- `01_prices.py`
- `02_prices.py` ✅
- `03_prices.py`
- `04_double_letter.py` ✅
- `05_first_jump.py` _extra_
- `06_first_long_gap.py` _extra_

## Day 4: What a find gives back

**Today you'll** choose what a find gives back, and tell a find apart from the other labels.

- `01_names.py`
- `02_names.py` ✅
- `03_names.py`
- `04_any_vegetarian.py` ✅
- `05_first_in_row.py` _extra_
- `06_cheapest_after.py` _extra_
