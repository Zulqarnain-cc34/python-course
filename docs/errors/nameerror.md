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

```text
NameError: name 'nmae' is not defined
```

The name was created, then misspelled. Note what Python did *not* do here:
it offered no suggestion, even though `name` is sitting right there on the
line above. The suggestion only appears when the misspelling is close enough
by Python's own measure, and a two-letter transposition is not.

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
goes looking for a variable called `hello`.

This shows what the suggestions are really doing: Python looked for an
existing name that resembles the missing one and found `help`, a built-in
function. It is a real name, and it is not remotely what you meant. **Treat
"Did you mean" as a hint, never as an answer** — it proposes names that
exist, not the name you intended.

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

```text
NameError: name 'count' is not defined. Did you mean: 'round'?
```

Another unhelpful suggestion: `round` is a built-in, and nothing to do with
the problem. The name `count` existed, but only while `setup()` was running.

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
