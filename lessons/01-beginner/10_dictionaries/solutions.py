"""Lesson 09 - Dictionaries: solutions.

Run it:

    uv run python lessons/01-beginner/10_dictionaries/solutions.py
"""

# 4. Write it.
ages = {"Ada": 36, "Alan": 41, "Grace": 45}
ages["Edsger"] = 42

for who, age in ages.items():
    print(f"{who} is {age}")

print(f"Total: {sum(ages.values())}")

# 5. Extend it.
word = "bookkeeper"
counts = {}

for letter in word:
    counts[letter] = counts.get(letter, 0) + 1

print(counts)
