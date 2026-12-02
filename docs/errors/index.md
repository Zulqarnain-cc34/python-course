<!-- description: Python error messages in plain English. Find the error you got,
read what it actually means, and get the fix — with the real traceback text. -->

# Python error messages, explained

Paste an error into a search box and you get a content farm. This is the
alternative: every error message this course covers, with the exact text
Python prints, what it really means, and the fix — then a link to the lesson
that explains why it happens at all.

| If Python said | It means | Page |
|---|---|---|
| `IndentationError: unexpected indent` | a line is indented when nothing asked it to be | [IndentationError](indentationerror.md) |
| `IndentationError: expected an indented block` | something ended with `:` and nothing was indented under it | [IndentationError](indentationerror.md#expected-an-indented-block) |
| `IndentationError: unindent does not match any outer indentation level` | usually tabs and spaces mixed in one file | [IndentationError](indentationerror.md#unindent-does-not-match-any-outer-indentation-level) |
| `NameError: name 'x' is not defined` | that name has never been given a value | [NameError](nameerror.md) |
| `SyntaxError: Missing parentheses in call to 'print'` | you are following a Python 2 tutorial | [SyntaxError: print](syntaxerror-print.md) |
| `AttributeError: module 'x' has no attribute 'y'` | a typo, or your own file is shadowing the module | [AttributeError: module](attributeerror-module.md) |
| `command not found: python` | your shell, not Python — try `python3` or `py` | [command not found](command-not-found-python.md) |

## How to read any Python error

Three habits cover most of them:

1. **Read the last line first.** It names what went wrong. Everything above it
   is the route Python took to get there.
2. **Look at the `^^^^`.** Python marks the exact expression it choked on, not
   just the line.
3. **Trust the file and line number.** They are right. If the line looks
   innocent, the cause is usually the line above — an unclosed bracket or
   quote makes Python blame the next line.

```text
Traceback (most recent call last):          ← the report starts
  File "/home/you/script.py", line 2,       ← where
    print(nmae)                             ← the line
          ^^^^                              ← the exact fault
NameError: name 'nmae' is not defined       ← what. read this first.
```

## Missing an error?

This page covers the errors the course has reached. It grows with the
lessons — see the [roadmap](https://github.com/Zulqarnain-cc34/python-course#roadmap)
for what is coming, or
[open an issue](https://github.com/Zulqarnain-cc34/python-course/issues/new)
with the error you hit and it will get an entry.
