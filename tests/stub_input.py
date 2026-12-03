"""The answer every example gets when it asks a question.

A doc example that calls input() must never wait for a keyboard, and three
places need to agree on what it gets back: the fixture that patches input()
for doc examples, the runner that checks quoted error messages, and the one
that runs each lesson's solutions.py. Two conftest.py files cannot both be
imported by name, so it lives here instead.
"""

STUB_INPUT = "42"
