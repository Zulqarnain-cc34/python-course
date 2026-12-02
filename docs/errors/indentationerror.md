<!-- description: IndentationError in Python: unexpected indent, expected an
indented block, and unindent does not match. What each one means, and the fix. -->

# IndentationError in Python

Python has three indentation errors and they don't mean the same thing. Find
the one you got:

- [`unexpected indent`](#unexpected-indent). A line is indented when nothing
  asked it to be.
- [`expected an indented block`](#expected-an-indented-block). A line opened a
  block and nothing was indented under it.
- [`unindent does not match any outer indentation level`](#unindent-does-not-match-any-outer-indentation-level).
  A line went back out to a width that lines up with nothing.

Underneath all three is one fact: in Python, indentation is grammar. Most
languages use `{` and `}` to say which lines belong inside an `if` or a loop.
Python uses the whitespace itself, so a space in the wrong place breaks the
sentence.

## `unexpected indent`

```{.python notest}
x = 1
  y = 2
```

```text
  File "/home/you/script.py", line 2
    y = 2
IndentationError: unexpected indent
```

**What happened.** Line 2 starts further right than line 1, but line 1 didn't
open a block. It's a plain assignment, not an `if`, `for`, `while`, `def` or
`class`. Indentation in Python only ever means "this sits inside that", and
there's nothing here for line 2 to sit inside.

**The fix.** Delete the leading spaces so the line starts at the same column
as the one above. If it was *supposed* to be inside something, check that the
line above ends with a colon.

## `expected an indented block`

```{.python notest}
if True:
print("hi")
```

```text
  File "/home/you/script.py", line 2
    print("hi")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 1
```

**What happened.** The colon on line 1 promised a block and line 2 didn't
deliver one. Python 3.10 and later tell you which line made the promise:
*after 'if' statement on line 1*.

**The fix.** Indent the body by four spaces. Anything ending in a colon needs
at least one indented line under it, so that's `if`, `else`, `for`, `while`,
`def`, `class`, `with` and `try`. If you really do want an empty block, put
`pass` in it.

## `unindent does not match any outer indentation level`

```{.python notest}
def f():
    x = 1
   y = 2
```

```text
  File "/home/you/script.py", line 3
    y = 2
         ^
IndentationError: unindent does not match any outer indentation level
```

**What happened.** Line 3 is indented three spaces. Python is looking for a
level that already exists, which here means four spaces (inside the function)
or zero (outside it). Three is neither.

This is usually tabs and spaces mixed in one file. It looks fine in your
editor, because a tab is drawn as four or eight columns, but Python counts
characters rather than pixels.

**The fix.** Pick four spaces per level and use them everywhere. In VS Code,
click *Spaces: 4* in the status bar and choose *Convert indentation to
spaces*. A formatter like [black](https://black.readthedocs.io/) will redo the
whole file for you.

## Why Python works this way

You were going to indent the code anyway. By making that the structure, Python
removes the chance of the braces and the indentation disagreeing. In C or
JavaScript this compiles happily and does the wrong thing:

```text
if (x)
    doThis();
    doThat();   // looks inside the if. isn't.
```

The price is that whitespace mistakes turn into errors you have to fix before
anything runs.

## Related

- [`SyntaxError: Missing parentheses in call to 'print'`](syntaxerror-print.md)
- [`NameError: name 'x' is not defined`](nameerror.md)
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-3-a-stray-space-at-the-start-of-a-line).
