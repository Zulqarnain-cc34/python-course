<!-- description: SyntaxError: Missing parentheses in call to print. Why Python 3
rejects print "hello", the fix, and how to spot the rest of the Python 2 code. -->

# SyntaxError: Missing parentheses in call to 'print'

```text
    print "Hello, world!"
    ^^^^^^^^^^^^^^^^^^^^^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
```

**What it means.** You wrote Python 2. Back then `print` was a statement built
into the language, like `if` or `return`, so it needed no brackets. In Python
3 it's an ordinary function, and calling a function means brackets.

**The fix.**

```python
print("Hello, world!")  # -> Hello, world!
```

## Why this error is special

Most of Python's messages just describe what the parser choked on. This one is
hand-written. The core developers knew millions of people would type this
exact line while following an old tutorial, so Python watches for it and tells
you the answer instead of shrugging with "invalid syntax".

Which gives you a free piece of information: whatever you're following was
written before 2020, when Python 2 was retired. Assume the rest of it is out
of date too.

## Other Python 2 code you'll meet

| Python 2 | Python 3 | What happens if you run the old form |
|---|---|---|
| `print "hi"` | `print("hi")` | this error |
| `raw_input()` | `input()` | `NameError: name 'raw_input' is not defined` |
| `except Exception, e:` | `except Exception as e:` | depends on your version, see below |
| `10 / 3` gives `3` | `10 / 3` gives `3.3333`, `10 // 3` gives `3` | no error, a wrong answer |

That last row is the dangerous one. Nothing breaks, the arithmetic is just
quietly different.

### The `except` row needs a warning

What `except Exception, e:` does depends on which Python you run:

- **Python 3.12 and 3.13** say `SyntaxError: multiple exception types must be
  parenthesized`. Clear enough, though it doesn't mention Python 2.
- **Python 3.14 and later** say nothing at all. Since 3.14 you can list
  several exception types without brackets, so that line now reads as "catch
  `Exception` or `e`". It parses, it runs, and it only breaks on the day
  something actually gets raised. Then you get
  `NameError: name 'e' is not defined`, pointing at the `except` line instead
  of at the Python 2 code behind it.

So on a current Python, old `except` syntax can sit in your file for months
before it bites. Write `except Exception as e:`.

## A note on the caret

```text
    print "Hello, world!"
    ^^^^^^^^^^^^^^^^^^^^^
```

Those `^^^^` mark the span Python couldn't parse. On a long line they're the
quickest way to find the problem: look at what sits directly above them
rather than rereading the file.

## Related

- [`NameError: name 'x' is not defined`](nameerror.md), which is what
  `raw_input()` gets you on Python 3.
- [`IndentationError`](indentationerror.md)
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-2-writing-print-without-brackets).
