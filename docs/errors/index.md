<!-- description: Python error messages in plain English: what IndentationError,
NameError, SyntaxError and friends actually mean, and the one-line fix for each. -->

# Python error messages, explained

Every error this course covers, with the exact text Python prints, what it
really means, and the fix. If you landed here from a search box with an error
pasted in it: find it below, read the fix, then follow the link to the lesson
that explains why it happens.

This page grows as the course does. Today it covers the errors from
[lesson 00](../01-beginner/00-setup.md).

## `IndentationError: unexpected indent`

```text
  File "/home/you/hello.py", line 1
    print("Hello, world!")
IndentationError: unexpected indent
```

**What it means.** A line starts with spaces or tabs where Python expected
none. Indentation in Python is not styling — it is how the language knows
which lines sit inside an `if`, a loop, or a function. A space in front of a
top-level line is therefore a grammar mistake, not an untidy one.

**The fix.** Delete the leading whitespace so the line starts hard against the
left margin. If the line *should* be inside a block, check that the line above
it ends with a colon. If your editor mixes tabs and spaces, set it to insert
four spaces and re-indent the file.

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-3-a-stray-space-at-the-start-of-a-line).

## `SyntaxError: Missing parentheses in call to 'print'`

```text
    print "Hello, world!"
    ^^^^^^^^^^^^^^^^^^^^^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
```

**What it means.** You wrote Python 2. In Python 2 `print` was a statement and
needed no brackets; in Python 3 it is an ordinary function, so it does. Most
tutorials older than 2020 are full of the old form.

**The fix.** `print("Hello, world!")`. If you are following a tutorial that
writes `print` without brackets, assume the rest of it is out of date too.

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-2-writing-print-without-brackets).

## `NameError: name 'x' is not defined`

```text
Traceback (most recent call last):
  File "/home/you/oops.py", line 1, in <module>
    print(hello)
          ^^^^^
NameError: name 'hello' is not defined. Did you mean: 'help'?
```

**What it means.** You used a name Python has never been given a value for.
The three usual causes: a typo, quotes missing around what was meant to be
text (`print(hello)` instead of `print("hello")`), or using a variable before
the line that creates it runs.

**The fix.** Check the spelling against where the name was assigned, and add
quotes if you meant text. Python 3.12 and later suggest a near-match — useful
when it is a typo, misleading when it is not, as above: `help` is a real
built-in, but it is not what was meant.

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#exercises).

## `AttributeError: module 'random' has no attribute 'randint'`

```text
AttributeError: module 'random' has no attribute 'randint' (consider renaming
'/home/you/random.py' since it has the same name as the standard library
module named 'random' and prevents importing that standard library module)
```

**What it means.** You named your own file after a module you import, so
`import random` found *your* file instead of Python's. The function really
does exist — just not in the file Python loaded.

**The fix.** Rename your file to something that describes what it does
(`dice_game.py`), and delete any `__pycache__` folder next to it. Python 3.12
and later add the parenthetical hint naming the guilty file; older versions
print only the first line, which is why this one has a reputation.

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-4-naming-your-file-after-something-python-owns).

## `command not found: python`

```text
$ python hello.py
command not found: python
```

**What it means.** This one is from your shell, not from Python. On macOS and
most Linux systems the command is `python3`; plain `python` either does not
exist or points at an ancient version. On Windows it is usually `py`.

**The fix.** Use `python3 hello.py`, or `py hello.py` on Windows. Inside a
project managed by [uv](https://docs.astral.sh/uv/), `uv run python hello.py`
always picks the version the project pins.

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-1-python-is-not-the-python-you-think).
