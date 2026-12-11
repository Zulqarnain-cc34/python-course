"""Lesson 13 - Modules & packages: the module the exercises import.

Run it on its own, and the guarded line at the bottom happens:

    uv run python lessons/02-intermediate/13_modules/greetings.py

Import it from solutions.py and that line is skipped, because __name__ is
then "greetings" rather than "__main__".
"""


def hello(name):
    return f"Hello, {name}!"


def shout(name):
    return f"HELLO, {name.upper()}!"


if __name__ == "__main__":
    print(hello("world"))
