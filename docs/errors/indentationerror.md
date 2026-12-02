<!-- description: IndentationError in Python explained: unexpected indent, expected
an indented block, and unindent does not match. What each means and the fix. -->

# IndentationError in Python

Python has three indentation errors and they mean different things. Find the
one you got:

- [`unexpected indent`](#unexpected-indent) — a line is indented when nothing
  asked it to be.
- [`expected an indented block`](#expected-an-indented-block) — a line opened a
  block and nothing was indented under it.
- [`unindent does not match any outer indentation level`](#unindent-does-not-match-any-outer-indentation-level)
  — a line went back out to a width that doesn't line up with anything.

All three are the same underlying fact: **in Python, indentation is grammar.**
Most languages use `{` and `}` to say which lines belong inside an `if` or a
loop; Python uses the whitespace itself. So a space in the wrong place is not
untidy, it is a sentence that doesn't parse.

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

**What happened.** Line 2 starts further right than line 1, but line 1 did not
open a block — it is a plain assignment, not an `if`, `for`, `while`, `def` or
`class`. Python indents only to show containment, so there is nothing for this
line to be inside of.

**The fix.** Delete the leading spaces so the line starts at the same column as
the one above it. If it was *supposed* to be inside something, check that the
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

**What happened.** The colon on line 1 promised a block, and line 2 did not
deliver one. Python 3.10 and later name the culprit for you: *after 'if'
statement on line 1*.

**The fix.** Indent the body by four spaces. Every line ending in a colon —
`if`, `else`, `for`, `while`, `def`, `class`, `with`, `try` — must be followed
by at least one indented line. If you genuinely want an empty block, write
`pass` as its body.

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
level that already exists — four (inside the function) or zero (outside it) —
and three is neither. This is the one that usually means **mixed tabs and
spaces**: the file looks aligned in your editor because a tab is displayed as
four or eight columns, but Python counts the characters, not the pixels.

**The fix.** Pick four spaces per level and use them everywhere. In VS Code,
click *Spaces: 4* in the status bar and choose *Convert indentation to spaces*.
A formatter such as [black](https://black.readthedocs.io/) will rewrite the
whole file consistently.

## Why Python works this way

Because the indentation you were going to write anyway is the only structure
there is, so it cannot drift out of step with the braces. In C or JavaScript
this compiles happily and does the wrong thing:

```text
if (x)
    doThis();
    doThat();   // looks inside the if. isn't.
```

Python makes that impossible. The cost is that whitespace mistakes become
errors — which is the trade you are paying for right now, and the reason the
error is loud rather than silent.

## Related

- [`SyntaxError: Missing parentheses in call to 'print'`](syntaxerror-print.md)
- [`NameError: name 'x' is not defined`](nameerror.md)
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-3-a-stray-space-at-the-start-of-a-line).
