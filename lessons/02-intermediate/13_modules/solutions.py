"""Lesson 13 - Modules & packages: solutions.

Run it:

    uv run python lessons/02-intermediate/13_modules/solutions.py
"""

import math

import greetings

# 4. Write it.
print(round(math.sqrt(2), 3))

# 5. Extend it. The import found greetings.py because it sits next to this
# file, and Python looks there before it looks anywhere else.
print(greetings.hello("Ada"))
print(greetings.shout("Alan"))
