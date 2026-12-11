"""Lesson 12 - Scope: solutions.

Run it:

    uv run python lessons/02-intermediate/12_scope/solutions.py
"""


# 4. Write it. best is local, so calling biggest twice cannot go wrong.
def biggest(numbers):
    best = numbers[0]
    for number in numbers:
        if number > best:
            best = number
    return best


print(biggest([3, 9, 4]))


# 5. Extend it. No global: the total goes in as an argument and comes back as
# a result, so the function can be read on its own.
def added(total, amount):
    return total + amount


total = added(0, 5)
total = added(total, 7)

print(total)
