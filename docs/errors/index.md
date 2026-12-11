<!-- description: Python error messages in plain English. Find the one you got,
read what it actually means, and get the fix, with the real traceback text. -->

# Python error messages, explained

Every error message this course covers, with the exact text Python prints,
what it actually means, and the fix. Each one links to the lesson that
explains why it happens at all.

| If Python said | It means | Page |
|---|---|---|
| `IndentationError: unexpected indent` | a line is indented when nothing asked it to be | [IndentationError](indentationerror.md) |
| `IndentationError: expected an indented block` | something ended with `:` and nothing was indented under it | [IndentationError](indentationerror.md#expected-an-indented-block) |
| `IndentationError: unindent does not match any outer indentation level` | usually tabs and spaces mixed in one file | [IndentationError](indentationerror.md#unindent-does-not-match-any-outer-indentation-level) |
| `NameError: name 'x' is not defined` | that name has never been given a value | [NameError](nameerror.md) |
| `ValueError: invalid literal for int() with base 10` | `int()` was handed text that is not a whole number | [ValueError: int](valueerror-int.md) |
| `SyntaxError: Missing parentheses in call to 'print'` | you're following a Python 2 tutorial | [SyntaxError: print](syntaxerror-print.md) |
| `AttributeError: module 'x' has no attribute 'y'` | a typo, or one of your files is shadowing the module | [AttributeError: module](attributeerror-module.md) |
| `ModuleNotFoundError: No module named 'x'` | a typo, a package you never installed, or a file Python cannot see | [ModuleNotFoundError](modulenotfounderror.md) |
| `UnboundLocalError: cannot access local variable` | a name you assign to inside a function is local to all of it | [UnboundLocalError](unboundlocalerror.md) |
| `command not found: python` | your shell talking, not Python. Try `python3` or `py` | [command not found](command-not-found-python.md) |

## How to read any Python error

Three habits cover most of them.

Read the last line first. It says what went wrong. Everything above it is the
route Python took to get there.

Look at the `^^^^`. Python marks the exact expression it choked on, which is
usually narrower than the whole line.

Trust the file and line number, because they're right. If the line looks
innocent, check the one above it. An unclosed bracket or quote makes Python
blame the next line down.

```text
Traceback (most recent call last):          ← the report starts
  File "/home/you/script.py", line 2,       ← where
    print(nmae)                             ← the line
          ^^^^                              ← the exact fault
NameError: name 'nmae' is not defined       ← what. read this first.
```

## Missing an error?

This page covers the errors the course has reached so far, and it grows as the
lessons do. The [roadmap](https://github.com/Zulqarnain-cc34/python-course#progress)
says what's coming. If you hit something that isn't here,
[open an issue](https://github.com/Zulqarnain-cc34/python-course/issues/new)
and it'll get an entry.
