"""Lesson 08 - Tuples: solutions.

Run it:

    uv run python lessons/01-beginner/08_tuples/solutions.py
"""

# 4. Write it.
scores = ("Ada", 90, 72)
name, first, second = scores

print(f"{name} scored {first + second} in total")

# 5. Extend it.
people = [("Ada", 90), ("Alan", 72), ("Grace", 88)]
total = 0

for person_name, score in people:
    print(f"{person_name}: {score}")
    total = total + score

print(f"Total: {total}")
