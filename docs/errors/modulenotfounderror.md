<!-- description: ModuleNotFoundError: No module named 'x' in Python. Three
causes: a typo, a package you never installed, and a module Python cannot see
from where it looks. -->

# ModuleNotFoundError: No module named 'x'

```text
Traceback (most recent call last):
  File "/home/you/script.py", line 1, in <module>
    import maths
ModuleNotFoundError: No module named 'maths'
```

**What it means.** Python went looking for a module by that name and found
nothing. It looks in the folder the running script came from, then in the
places the standard library and installed packages live, and when it reaches
the end of that list it stops the program on the spot. Nothing below the
import line runs, which is why the rest of your code looks untouched.

Three things cause it, and the fixes have nothing in common, so it is worth
working out which one you have before changing anything.

## Cause 1: a typo in the name

```{.python notest}
import maths
```

```text
ModuleNotFoundError: No module named 'maths'
```

The module is `math`, with no `s`. Python offers no "Did you mean" guess for
a module name the way it does for a variable, so a one-letter slip and a
completely wrong name produce the same message.

**Fix:** correct the spelling.

```python
import math

print(math.sqrt(16))  # -> 4.0
```

## Cause 2: the package was never installed

```{.python notest}
import numpy
```

```text
ModuleNotFoundError: No module named 'numpy'
```

This one is not a mistake in your code. `numpy` is not part of Python: it is
a package somebody else wrote, and it has to be downloaded before it can be
imported. The message is identical to a typo's, which is why a beginner
following a tutorial can lose an hour here.

**Fix:** install it. `python -m pip install numpy` is the plain way, and
inside a project `uv add numpy` is the one this course uses. Both belong in a
virtual environment, which gets a lesson of its own later.

The test for which cause you have: if the name appears in
[the standard library list](https://docs.python.org/3/library/index.html),
it is a typo or cause 3. If it does not, you need to install something.

## Cause 3: your own module is somewhere Python is not looking

```{.python notest}
import greetings
```

```text
ModuleNotFoundError: No module named 'greetings'
```

You wrote `greetings.py` yourself, so it exists. Python still cannot find it,
because it looks next to the script it is running rather than everywhere on
the disk.

**What happened.** `python ~/work/party.py` puts `~/work` at the front of the
search list. If `greetings.py` is in `~/downloads`, or one folder up, or
inside a subfolder, it is not on that list and may as well not exist.

**Fix:** put the module in the same folder as the script that imports it. If
it belongs in a subfolder, make that folder a package and import through it,
as `from shapes.circle import area`.

A rename counts as this too. `Greetings.py` is a different file from
`greetings.py` on Linux and macOS, and the import is case-sensitive on every
system.

## Related

- [`AttributeError: module 'x' has no attribute 'y'`](attributeerror-module.md),
  for when the import works and one of your own files was imported instead of
  the module you wanted.
- [`NameError: name 'x' is not defined`](nameerror.md), for when the import
  worked and you forgot the dot after it.
- All of them: [Python error messages, explained](index.md)

**Covered in** [13 · Modules & packages](../02-intermediate/13-modules.md#mistake-2-a-typo-in-the-module-name).
