<!-- description: UnboundLocalError in Python: cannot access local variable
where it is not associated with a value. Why assigning to a name makes it
local, and the two fixes. -->

# UnboundLocalError: cannot access local variable

```text
Traceback (most recent call last):
  File "/home/you/script.py", line 8, in <module>
    bump()
  File "/home/you/script.py", line 5, in bump
    score = score + 1
            ^^^^^
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

**What it means.** Python decided this name is local to the function, and
then the function read it before giving it a value. The name probably does
exist outside the function, which is what makes the message look wrong.

The rule behind it is the surprising part. Python works out which names are
local by reading the whole function once, before running any of it. If a
name is assigned anywhere in the function, it is local *everywhere* in that
function, including on lines above the assignment. The value outside is not
consulted, because as far as that function is concerned there is no outside
name of that spelling at all.

## Cause 1: reading a name you also assign to

```{.python notest}
score = 10


def bump():
    score = score + 1


bump()
```

```text
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

The `score` on the right is the local one, and it has nothing in it yet. The
`score = 10` at the top of the file is a different name that happens to be
spelled the same.

`score += 1` is an assignment as well, so it trips the same wire and produces
the same message. That is how most people arrive here.

**The fix.** Take it in as a parameter and hand it back:

```python
score = 10


def bumped(score):
    return score + 1


score = bumped(score)

print(score)  # -> 11
```

If it genuinely has to be the name at the top of the file, say so with
`global`:

```python
score = 10


def bump():
    global score
    score = score + 1


bump()

print(score)  # -> 11
```

The first version is better almost every time. It can be read on its own and
called twice without the answer depending on what happened earlier.

## Cause 2: reading it above the line that sets it

```{.python notest}
def show():
    print(label)
    label = "set"


show()
```

```text
UnboundLocalError: cannot access local variable 'label' where it is not associated with a value
```

Here there is no outer name at all, and the message is still not `NameError`,
because `label` is assigned further down and so it is local. Python read the
function before running it and already knew.

**The fix.** Move the assignment above the line that reads it.

```python
def show():
    label = "set"
    print(label)  # -> set


show()
```

## If your Python says something different

```text
UnboundLocalError: local variable 'score' referenced before assignment
```

That is the same error with the wording Python 3.10 and earlier used. It
changed in 3.11. Most of the answers you will find online quote the old one,
and they are about this page's problem.

## Related

- [`NameError: name 'x' is not defined`](nameerror.md), for a name that is
  not local and does not exist outside either.
- All of them: [Python error messages, explained](index.md)

**Covered in** [12 · Scope](../02-intermediate/12-scope.md#mistake-2-reading-a-name-you-also-assign-to).
