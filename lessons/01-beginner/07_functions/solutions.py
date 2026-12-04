"""Lesson 07 - Functions: solutions.

Run it:

    uv run python lessons/01-beginner/07_functions/solutions.py
"""


# 4. Write it.
def area(width, height):
    return width * height


print(area(3, 4))


# 5. Extend it. The formatting lives in one place, so changing how money
# looks is one edit rather than a hunt through the program.
def as_money(pence):
    return f"£{pence / 100:.2f}"


amount = int(input("How many pence? "))
print(as_money(amount))
