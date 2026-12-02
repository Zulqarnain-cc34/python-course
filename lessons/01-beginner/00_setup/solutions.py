"""Lesson 00 - Setup & running Python: solutions.

Run it:

    uv run python lessons/01-beginner/00_setup/solutions.py
"""

import sys

# 4. Write it.
print("Ada")
print("Python")
print(7 * 2)  # -> 14

# 5. Extend it.
print("Running Python " + sys.version.split()[0])  # -> e.g. Running Python 3.14.10

# The read-and-answer exercises, for reference.
#
# 1. Predict: "one" then "two". The bare 2 + 2 prints nothing.
# 2. Fix: the leading space gives IndentationError: unexpected indent.
# 3. Order: a name has to be assigned before the line that prints it.
