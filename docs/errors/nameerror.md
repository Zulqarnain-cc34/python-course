<!-- description: NameError: name 'x' is not defined in Python. The four things
that actually cause it, how to read the traceback, and how to fix each one. -->

# NameError: name 'x' is not defined

```text
Traceback (most recent call last):
  File "/home/you/script.py", line 2, in <module>
    print(nmae)
          ^^^^
NameError: name 'nmae' is not defined
```

**What it means.** You used a name that Python has never been given a value
for. Not "the variable is empty" — the name does not exist at all. Python only
knows a name after a line that creates it has *run*.

There are four causes, and the traceback tells you which one you have if you
read it from the bottom up: the last line names the missing name, and the
`^^^^` marks exactly where it was used.

## Cause 1: a typo

```{.python notest}
name = "Ada"
print(nmae)
```

The name was created, then misspelled. Python 3.12 and later often guess the
intended name — `Did you mean: 'name'?` — which makes this the quickest one to
spot.

**Fix:** correct the spelling. Python is case-sensitive too, so `Name` and
`name` are different names.

## Cause 2: missing quotes around text

```{.python notest}
print(hello)
```

```text
NameError: name 'hello' is not defined. Did you mean: 'help'?
```

Without quotes, `hello` is not the word "hello" — it is a *name*, and Python
goes looking for a variable called `hello`. The suggestion here is actively
misleading: `help` is a real built-in function, but it is not what you meant.

**Fix:** `print("hello")`. If you want text, it needs quotes.

## Cause 3: using a name before the line that creates it

```{.python notest}
print(total)
total = 5
```

Python runs top to bottom. At line 1 the name does not exist yet, even though
line 2 is right there — a file is a sequence of steps, not a description that
Python reads as a whole.

**Fix:** move the assignment above the use.

## Cause 4: the name exists, but not *here*

A name created inside a function is not visible outside it:

```{.python notest}
def setup():
    count = 0

setup()
print(count)
```

**Fix:** `return` the value and catch it (`count = setup()`). Scope gets a
lesson of its own later in the course.

## How to read the traceback

```text
Traceback (most recent call last):          ← start of the report
  File "/home/you/script.py", line 2,       ← which file and line
    print(nmae)                             ← the line itself
          ^^^^                              ← the exact expression at fault
NameError: name 'nmae' is not defined       ← what went wrong
```

Always read the **last line first**. Everything above it is the path Python
took to get there, which matters once functions call functions.

## Related

- [`AttributeError: module 'x' has no attribute 'y'`](attributeerror-module.md)
  — the name exists, but not inside that module.
- [`IndentationError`](indentationerror.md)
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#exercises).
