<!-- description: ValueError: invalid literal for int() with base 10. Why int()
refuses your text, for a decimal, a comma, an empty answer, and a word. -->

# ValueError: invalid literal for int() with base 10

`int()` is strict. It converts text that is a whole number and refuses
everything else, and the thing it refused is printed at the end of the
message in quotes. Find yours:

- [`'twelve'`](#a-word-not-a-number). The text isn't a number at all.
- [`''`](#nothing-at-all). The text is empty, usually because someone pressed
  Enter without typing.
- [`'3.5'`](#a-decimal-point). A decimal. `int()` will not round for you.
- [`'1,000'`](#a-comma-or-a-currency-sign). A thousands separator, a `£`, a
  `%` or a stray letter.

The quoted part is the most useful thing on the line. If it looks empty, or
has a space you didn't expect, that is the bug.

## A word, not a number

```{.python notest}
age = int("twelve")
```

```text
ValueError: invalid literal for int() with base 10: 'twelve'
```

**What happened.** `int()` reads digits. `twelve` is a word, and Python does
not spell numbers out. This is most often an `input()` that the person
answered in words, or answered in the wrong order.

**The fix.** Check before you convert. `isdigit()` is true only when every
character is a digit, so it rejects words, decimals and negatives alike.

```python
answer = "twelve"

if answer.isdigit():
    print(int(answer) + 1)
else:
    print(f"{answer} is not a whole number")  # -> twelve is not a whole number
```

## Nothing at all

```{.python notest}
age = int("")
```

```text
ValueError: invalid literal for int() with base 10: ''
```

**What happened.** The two quotes at the end have nothing between them. The
text was empty, which almost always means an `input()` the person answered by
pressing Enter.

**The fix.** The same check catches it, because an empty string has no digits
in it:

```python
print("".isdigit())  # -> False
```

## A decimal point

```{.python notest}
price = int("3.5")
```

```text
ValueError: invalid literal for int() with base 10: '3.5'
```

**What happened.** This one surprises people, because `3.5` *is* a number.
But `int()` converts whole numbers only, and it will not quietly throw away
the `.5` for you. Python would rather refuse than guess.

**The fix.** Use `float()` when the answer can have a decimal point, and
convert afterwards if you really want a whole number.

```python
price = float("3.5")

print(price)  # -> 3.5
print(int(price))  # -> 3
```

`int()` on a float cuts the decimal off rather than rounding, so `3.9`
becomes `3`. `round()` is the one that rounds.

## A comma or a currency sign

```{.python notest}
total = int("1,000")
```

```text
ValueError: invalid literal for int() with base 10: '1,000'
```

**What happened.** People write numbers the way people read them. `int()`
accepts digits and a leading sign, nothing else, so a thousands separator or
a `£` stops it.

**The fix.** Take the extra characters out first.

```python
typed = "1,000"
digits = typed.replace(",", "")

print(int(digits) + 1)  # -> 1001
```

## Why Python works this way

Spaces are the exception that proves the rule: `int()` strips them, because
whitespace around an answer is never meaningful.

```python
print(int("  12  "))  # -> 12
```

Everything else it refuses, and that refusal is deliberate. A language that
guessed that `"3.5"` meant `3`, or that `"1,000"` meant `1000`, would be
right most of the time and silently wrong the rest, in a way you would only
find out about later. An error on the line that caused it is cheaper.

`float()` is just as strict, with its own wording:

```{.python notest}
float("twelve")
```

```text
ValueError: could not convert string to float: 'twelve'
```

## Related

- [NameError: name 'x' is not defined](nameerror.md), when the name itself is
  the problem rather than its value.
- [SyntaxError: Missing parentheses in call to 'print'](syntaxerror-print.md).
- [IndentationError in Python](indentationerror.md).

**Covered in** [04 · Input & output](../01-beginner/04-input-output.md#mistake-2-assuming-the-answer-is-a-number-at-all).
