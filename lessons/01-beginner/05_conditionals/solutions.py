"""Lesson 05 - Booleans & conditionals: solutions.

Run it:

    uv run python lessons/01-beginner/05_conditionals/solutions.py

It asks two questions, so type an answer to each one.
"""

# 4. Write it.
number = int(input("A number: "))

if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")

# 5. Extend it.
mark = int(input("Mark out of 100? "))

if mark >= 70:
    print("A")
elif mark >= 60:
    print("B")
elif mark >= 50:
    print("C")
else:
    print("fail")
