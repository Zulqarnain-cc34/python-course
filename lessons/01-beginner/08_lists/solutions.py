"""Lesson 07 - Lists: solutions.

Run it:

    uv run python lessons/01-beginner/08_lists/solutions.py

It asks three questions, so type a word for each one.
"""

# 4. Write it.
multiples = []

for n in range(1, 6):
    multiples.append(n * 3)

print(multiples)
print(sum(multiples))

# 5. Extend it.
words = []

for n in range(3):
    words.append(input(f"Word {n + 1}: "))

print(sorted(words))
