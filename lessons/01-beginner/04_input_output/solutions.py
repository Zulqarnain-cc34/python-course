"""Lesson 04 - Input & output: solutions.

Run it:

    uv run python lessons/01-beginner/04_input_output/solutions.py

It asks four questions, so type an answer to each one.
"""

# 4. Write it.
name = input("What is your name? ")
town = input("Where do you live? ")

print(f"{name} lives in {town}.")

# 5. Extend it.
count = int(input("How many? "))
price = float(input("Price each? "))

print(f"Total: £{count * price:.2f}")
