<!-- description: AttributeError: module has no attribute. Two causes: a typo,
or one of your own files shadowing a standard library module. Both fixes here. -->

# AttributeError: module 'x' has no attribute 'y'

```text
AttributeError: module 'math' has no attribute 'sqr'. Did you mean: 'sqrt'?
```

**What it means.** The module imported fine. The thing you asked it for isn't
in there. Two different problems produce this, and they look identical until
you check which one you've got.

## Cause 1: a typo in the function name

```{.python notest}
import math

print(math.sqr(9))
```

It's `sqrt`, not `sqr`. Python 3.12 and later suggest the near miss, which
usually ends the investigation on the spot.

**Fix:** correct the name. If you want to see what a module actually offers,
ask it:

```python
import math

print("sqrt" in dir(math))  # -> True
print(len(dir(math)) > 50)  # -> True
```

## Cause 2: your own file is shadowing the module

This is the one that costs people an afternoon. Save a file as `random.py`,
then:

```{.python notest}
import random

print(random.randint(1, 6))
```

```text
AttributeError: module 'random' has no attribute 'randint' (consider renaming
'/home/you/random.py' since it has the same name as the standard library
module named 'random' and prevents importing that standard library module)
```

**What happened.** When you write `import random`, Python looks in the current
directory before it looks in the standard library. It finds your file and
imports that, so `random` now means your file, `randint` really isn't in it,
and the real module is out of reach.

**Fix:**

1. Rename your file after what it does, so `dice_game.py` rather than
   `random.py`.
2. Delete the `__pycache__` folder next to it. It holds a compiled copy of
   your shadowing module and can keep the error going after the rename.

Python 3.12 and later add that hint in brackets with the filename in it. Older
versions print only the first line, which is how this mistake got its
reputation.

## Names worth avoiding for your own files

`random.py`, `math.py`, `string.py`, `time.py`, `json.py`, `csv.py`, `email.py`,
`test.py`, `types.py`, `code.py`, `select.py`, `socket.py`, `queue.py`.

If a name sounds like a general purpose idea, assume the standard library took
it years ago.

## Related

- [`ModuleNotFoundError: No module named 'x'`](modulenotfounderror.md), where
  the import itself failed rather than the name inside it.
- [`NameError: name 'x' is not defined`](nameerror.md), where the name doesn't
  exist anywhere at all, rather than just not in that module.
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-4-naming-your-file-after-something-python-owns).
