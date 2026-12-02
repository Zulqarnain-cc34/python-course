"""Lesson 00 · Setup & running Python — solutions.

Run it:

    uv run python lessons/01-beginner/00_setup/solutions.py
"""

import sys

# 1. Say hello.
print("Hello, Ada!")

# 2. Minutes in a week.
print(60 * 24 * 7)  # -> 10080

# 3. Three lines, one file.
print("Ada")
print("Python")
print(7 * 2)  # -> 14

# 4. Which Python is this?
print(sys.version.split()[0])  # -> e.g. 3.14.10
print(sys.version_info >= (3, 12))  # -> True

# 5. Reading a traceback: `print(hello)` raises NameError, because `hello`
#    without quotes is a name Python has never been given a value for.
try:
    print(hello)  # noqa: F821
except NameError as error:
    print(f"NameError: {error}")  # -> NameError: name 'hello' is not defined
