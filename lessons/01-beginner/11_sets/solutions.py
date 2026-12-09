"""Lesson 11 - Sets: solutions.

Run it:

    uv run python lessons/01-beginner/11_sets/solutions.py
"""

# 4. Write it.
sentence = input("A sentence: ")
words = set(sentence.split())

print(f"{len(words)} different words")

# 5. Extend it. sorted() is doing real work: a set has no order of its own,
# so without it these three letters come out unpredictably.
first = set("python")
second = set("typing")

print(sorted(first & second))
