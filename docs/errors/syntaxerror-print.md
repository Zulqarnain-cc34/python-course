<!-- description: SyntaxError: Missing parentheses in call to print. Why Python 3
rejects print "hello", how to fix it, and how to spot other Python 2 code. -->

# SyntaxError: Missing parentheses in call to 'print'

```text
    print "Hello, world!"
    ^^^^^^^^^^^^^^^^^^^^^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
```

**What it means.** You wrote Python 2. In Python 2, `print` was a *statement*
built into the language, like `if` or `return`, so it took no brackets. In
Python 3 it is an ordinary function, so calling it needs brackets like any
other call.

**The fix.**

```python
print("Hello, world!")  # -> Hello, world!
```

## Why this error is special

Most of Python's error messages describe what the parser found. This one is a
hand-written special case: the core developers knew that millions of people
would hit exactly this line while following an old tutorial, so Python checks
for it and tells you the answer instead of saying "invalid syntax".

That tells you something useful: **if you hit this, the material you are
following predates 2020**, when Python 2 reached end of life. Expect the rest
of it to be out of date too.

## Other Python 2 code you will meet

| Python 2 | Python 3 | What happens if you run the old form |
|---|---|---|
| `print "hi"` | `print("hi")` | this error |
| `raw_input()` | `input()` | `NameError: name 'raw_input' is not defined` |
| `except Exception, e:` | `except Exception as e:` | depends on your version — see below |
| `10 / 3` gives `3` | `10 / 3` gives `3.3333`, `10 // 3` gives `3` | no error, a wrong answer |

The last row is the dangerous one: no error, just quietly different arithmetic.

### The `except` row needs a warning

What `except Exception, e:` does now depends on the version you run:

- **Python 3.12 and 3.13:** `SyntaxError: multiple exception types must be
  parenthesized` — clear enough, if not obviously about Python 2.
- **Python 3.14 and later:** *no error at all.* Python 3.14 allows multiple
  exception types without brackets, so that line now means "catch `Exception`
  or `e`". It parses, it runs, and it only fails if something is actually
  raised — then you get `NameError: name 'e' is not defined`, pointing at the
  `except` line rather than at the Python 2 code that caused it.

So on a current Python, old `except` syntax can pass silently until the day
something goes wrong. Write `except Exception as e:`.

## A note on the caret

```text
    print "Hello, world!"
    ^^^^^^^^^^^^^^^^^^^^^
```

The `^^^^` under the line is Python showing you the span it could not parse.
In a long line it is the fastest way to find the problem — look at what sits
directly above the carets, not at the whole file.

## Related

- [`NameError: name 'x' is not defined`](nameerror.md) — what `raw_input()`
  gives you on Python 3.
- [`IndentationError`](indentationerror.md)
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-2-writing-print-without-brackets).
