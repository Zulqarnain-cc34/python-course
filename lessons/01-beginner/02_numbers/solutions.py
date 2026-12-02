"""Lesson 02 - Numbers & operators: solutions.

Run it:

    uv run python lessons/01-beginner/02_numbers/solutions.py
"""

# 4. Write it.
flour_for_4 = 350
per_person = flour_for_4 / 4
print(round(per_person * 7, 1))  # -> 612.5

# 5. Extend it.
total = 3725

hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60

print(f"{hours}h {minutes}m {seconds}s")  # -> 1h 2m 5s
