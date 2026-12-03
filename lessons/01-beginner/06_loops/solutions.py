"""Lesson 06 - Loops: solutions.

Run it:

    uv run python lessons/01-beginner/06_loops/solutions.py

It asks two questions, so type an answer to each one.
"""

# 4. Write it.
word = input("A word: ")

for letter in word:
    print(letter)

# 5. Extend it.
limit = int(input("Up to which number? "))
total = 0

for number in range(1, limit + 1):
    total = total + number

print(f"Total: {total}")
