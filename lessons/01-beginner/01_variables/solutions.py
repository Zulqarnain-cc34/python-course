"""Lesson 01 - Variables & types: solutions.

Run it:

    uv run python lessons/01-beginner/01_variables/solutions.py
"""

# 4. Write it.
name = "Ada"
age = 36
height = 1.68

print("I am", name + ",", age, "years old and", height, "metres tall")
print(type(name))  # -> <class 'str'>
print(type(age))  # -> <class 'int'>
print(type(height))  # -> <class 'float'>

# 5. Extend it.
a = "first"
b = "second"
print(a, b)  # -> first second

temp = a
a = b
b = temp
print(a, b)  # -> second first

# Python's shortcut for the same swap, which makes sense once tuples turn up
# in lesson 08.
a, b = b, a
print(a, b)  # -> first second
