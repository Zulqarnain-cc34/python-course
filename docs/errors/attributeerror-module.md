<!-- description: AttributeError: module has no attribute. The two causes — a
typo, or your own file shadowing a standard library module — and both fixes. -->

# AttributeError: module 'x' has no attribute 'y'

```text
AttributeError: module 'math' has no attribute 'sqr'. Did you mean: 'sqrt'?
```

**What it means.** The module imported fine, but the thing you asked it for is
not in there. Two causes produce this, and they look identical until you check.

## Cause 1: a typo in the function name

```{.python notest}
import math

print(math.sqr(9))
```

The function is `sqrt`, not `sqr`. Python 3.12 and later suggest the near-miss,
which usually ends the investigation immediately.

**Fix:** correct the name. To see what a module really offers, ask it:

```python
import math

print("sqrt" in dir(math))  # -> True
print(len(dir(math)) > 50)  # -> True
```

## Cause 2: your own file is shadowing the module

This is the one that wastes an afternoon. Save a file as `random.py`, then:

```{.python notest}
import random

print(random.randint(1, 6))
```

```text
AttributeError: module 'random' has no attribute 'randint' (consider renaming
'/home/you/random.py' since it has the same name as the standard library
module named 'random' and prevents importing that standard library module)
```

**What happened.** When you write `import random`, Python searches the current
directory *before* the standard library. It finds your file, imports that, and
`randint` is genuinely not in it — your own file is now the module called
`random`, and the real one is unreachable.

**Fix:**

1. Rename your file to describe what it does: `dice_game.py`, not `random.py`.
2. Delete the `__pycache__` folder sitting next to it — it holds a compiled
   copy of the shadowing module and can keep the error alive after the rename.

Python 3.12 and later add the parenthetical hint naming the guilty file. On
older versions you get only the first line, which is why this mistake has the
reputation it does.

## Names worth avoiding for your own files

`random.py`, `math.py`, `string.py`, `time.py`, `json.py`, `csv.py`, `email.py`,
`test.py`, `types.py`, `code.py`, `select.py`, `socket.py`, `queue.py`.

If a name sounds like a general-purpose concept, assume the standard library
already took it.

## Related

- [`NameError: name 'x' is not defined`](nameerror.md) — the name does not
  exist anywhere, rather than not in that module.
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-4-naming-your-file-after-something-python-owns).
