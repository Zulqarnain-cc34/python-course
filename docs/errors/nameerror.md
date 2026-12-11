<!-- description: NameError: name 'x' is not defined in Python. The four things
that actually cause it, how to read the traceback, and the fix for each one. -->

# NameError: name 'x' is not defined

```text
Traceback (most recent call last):
  File "/home/you/script.py", line 2, in <module>
    print(nmae)
          ^^^^
NameError: name 'nmae' is not defined
```

**What it means.** You used a name Python has never been given a value for.
The name doesn't exist at all, which is different from a variable that exists
and happens to be empty. Python only knows a name once the line that creates
it has actually run.

Four things cause this. The traceback tells you which one you've got if you
read it from the bottom: the last line names the missing name, and the `^^^^`
shows where you used it.

## Cause 1: a typo

```{.python notest}
name = "Ada"
print(nmae)
```

```text
NameError: name 'nmae' is not defined
```

You created the name, then misspelled it. Notice Python offered no suggestion
here, even with `name` sitting on the line above. Suggestions only turn up
when the misspelling is close enough by Python's own measure, and swapping two
letters isn't close enough.

**Fix:** correct the spelling. Python is case-sensitive too, so `Name` and
`name` are two different names.

## Cause 2: missing quotes around text

```{.python notest}
print(hello)
```

```text
NameError: name 'hello' is not defined. Did you mean: 'help'?
```

Without quotes, `hello` isn't the word hello. It's a name, so Python goes
looking for a variable called `hello` and finds nothing.

This one also shows what the suggestions are doing. Python hunted for an
existing name that looks similar and came back with `help`, a built-in
function that has nothing to do with anything you wrote. The suggestion is a
hint, not an answer. It proposes names that exist, not the name you meant.

**Fix:** `print("hello")`. Text needs quotes.

## Cause 3: using a name before the line that creates it

```{.python notest}
print(total)
total = 5
```

Python runs top to bottom. When it reaches line 1 the name doesn't exist yet,
even though line 2 is right there in front of you. A file is a list of steps
Python carries out in order, so it hasn't read line 2 yet.

**Fix:** move the assignment above the line that uses it.

## Cause 4: the name exists, but not *here*

A name created inside a function isn't visible outside it:

```{.python notest}
def setup():
    count = 0

setup()
print(count)
```

```text
NameError: name 'count' is not defined. Did you mean: 'round'?
```

Another unhelpful guess. `round` is a built-in with nothing to do with your
code. `count` did exist, but only while `setup()` was running, and it went
away when the function finished.

**Fix:** `return` the value and catch it, so `count = setup()`. This is what
[lesson 12](../02-intermediate/12-scope.md) is about.

## How to read the traceback

```text
Traceback (most recent call last):          ← start of the report
  File "/home/you/script.py", line 2,       ← which file and line
    print(nmae)                             ← the line itself
          ^^^^                              ← the exact expression at fault
NameError: name 'nmae' is not defined       ← what went wrong
```

Read the last line first. Everything above it is the route Python took to get
there, which starts mattering once your functions call other functions.

## Related

- [`UnboundLocalError: cannot access local variable`](unboundlocalerror.md),
  where the name is local to the function and has no value yet, rather than
  missing altogether.
- [`AttributeError: module 'x' has no attribute 'y'`](attributeerror-module.md),
  where the name exists but not inside that module.
- [`IndentationError`](indentationerror.md)
- All of them: [Python error messages, explained](index.md)

**Covered in** [01 · Variables & types](../01-beginner/01-variables.md#mistake-2-using-a-name-before-it-has-a-value).
