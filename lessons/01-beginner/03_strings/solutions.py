"""Lesson 03 - Strings: solutions.

Run it:

    uv run python lessons/01-beginner/03_strings/solutions.py
"""

# 4. Write it.
full = "Ada Lovelace"
space = full.find(" ")

print(full[0] + "." + full[space + 1] + ".")  # -> A.L.

# 5. Extend it.
word = "strings"

print(word[::-1])  # -> sgnirts
print(word[len(word) // 2])  # -> i
