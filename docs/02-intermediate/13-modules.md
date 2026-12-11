# 13 · Modules & packages

> **In one sentence:** A module is one `.py` file: `import` brings all of it
> in behind a dot, `from` lifts a single name out, and a package is a folder
> of modules.

## Warm-up

<!-- draws on: 00, 03, 07 -->

Three from earlier, and each one comes back on this page.

**1.** You have a function called `shout`. What is the difference between
`shout` and `shout("hi")`?

<details markdown>
<summary>Answer</summary>

`shout` is the function itself. `shout("hi")` is the result of running it.
Importing a function hands you the first of those, and you still have to call
it.

</details>

**2.** What does the dot in `"hello".upper()` mean?

<details markdown>
<summary>Answer</summary>

The thing on the left owns the thing on the right. `math.sqrt` reads exactly
the same way: `sqrt` belongs to `math`.

</details>

**3.** How do you run a file called `dice.py`?

<details markdown>
<summary>Answer</summary>

`python dice.py`, from the folder the file is in. A module is one of those
files seen from the other side: not run, but borrowed from.

</details>

## What & why

[Lesson 07](../01-beginner/07-functions.md) gave you a way to name a piece of
work and use it again. The limit is the file. Write `celsius_to_f` in
`weather.py` and it belongs to `weather.py`; the next program you write needs
its own copy, and now there are two copies to keep in step.

A **module** is the way out. A module is a `.py` file whose names another file
can borrow. There is nothing special inside one: no marker at the top, no
registering it anywhere. A file becomes a module the moment something imports
it.

Python arrives with two hundred of them, which together are called the
**standard library**. `math`, `statistics`, `json` and `pathlib` are already
on your machine, written and maintained by people who do this for a living,
and reaching for one of those is almost always better than writing your own.
A few, `math` among them, are written in C rather than Python, which changes
nothing about how you import them.

Three things to know, and the second is the one that catches people:

- **`import math` gives you one new name.** Not `sqrt`, not `pi`. Just
  `math`, with everything else behind the dot. That is the point of it: two
  modules can both have an `area` and neither is in the other's way.
- **`from math import sqrt` lifts the name out.** Shorter to type, and from
  then on `sqrt` is an ordinary name in your file, which means it can be
  shadowed and it can shadow.
- **A package is a folder of modules.** The same idea one level up, with dots
  in the import line where the folders are.

## Syntax

```python
import math

print(math.sqrt(16))  # -> 4.0
```

## Worked examples

### Example 1: import the module, reach in with a dot

```python
import math

print(math.sqrt(144))  # -> 12.0
print(math.floor(3.7))  # -> 3
print(math.pi)  # -> 3.141592653589793
```

`import math` loaded the module once and gave you a single name for it.
`math.pi` is not a call, just a value kept in there, printed to as many
digits as a float holds.

### Example 2: `from` lifts a name straight in

```python
from statistics import mean, median

scores = [7, 2, 9, 4, 8]

print(mean(scores))  # -> 6
print(median(scores))  # -> 7
```

No `statistics.` in front of either one. Several names can come across on one
line, and a name can be renamed on the way in:

```python
import statistics as stats

print(stats.mean([10, 20, 30]))  # -> 20
```

`as` is worth knowing early, because most of the big libraries you meet
later have a conventional short name, and everybody's code uses it.

### Example 3: predict this one

Decide what all three lines print before you press Run.

```python
import math
from math import pi

print(pi == math.pi)
print(round(math.e, 2))
print(math.gcd(12, 18))
```

<details markdown>
<summary>What it prints</summary>

```text
True
2.72
6
```

`from math import pi` did not make a new value. `pi` and `math.pi` are two
names for the same one, which is why the first line is `True`.

</details>

### Example 4: a module of your own

Two files, saved side by side in one folder. First the module:

<!-- file: greetings.py -->

```{.python notest}
def hello(name):
    return f"Hello, {name}!"
```

Then the program that borrows from it:

<!-- file: party.py -->

```{.python notest}
import greetings

print(greetings.hello("Ada"))
print(greetings.hello("Alan"))
```

`python party.py` prints:

<!-- run: party.py -->

```text
Hello, Ada!
Hello, Alan!
```

The Run button cannot do this one, because a page is one file and the example
is two. Save them yourself and run `party.py`. The import finds `greetings`
because Python looks in the folder the running script came from before it
looks anywhere else.

### Example 5: one file, two jobs

A module usually wants to be runnable on its own as well, if only to show
what it does. The snag is that anything you put at the bottom of it runs when
another file imports it too, which is rarely what you meant.

`__name__` is how a file tells the difference. Run a file directly and Python
sets it to `__main__`:

```python
print(__name__)  # -> __main__
```

Import that same file and `__name__` is the module's own name instead. So a
block guarded by `__main__` runs one way and not the other:

<!-- file: greetings.py -->

```{.python notest}
def hello(name):
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(hello("world"))
```

<!-- file: party.py -->

```{.python notest}
import greetings

print(greetings.hello("Ada"))
print(greetings.hello("Alan"))
```

`python greetings.py` runs the guarded line:

<!-- run: greetings.py -->

```text
Hello, world!
```

`python party.py` imports the same file and never reaches it:

<!-- run: party.py -->

```text
Hello, Ada!
Hello, Alan!
```

That guard is probably the most-copied line in Python. It means "only when
this file is the one being run".

### Example 6: a package is a folder of modules

Once there are more than a few modules, put them in a folder. A folder of
modules is a package, and the dots in an import line follow the folders.

<!-- file: shapes/__init__.py -->

```{.python notest}
"""Shapes, measured."""
```

<!-- file: shapes/circle.py -->

```{.python notest}
import math


def area(radius):
    return math.pi * radius**2
```

<!-- file: shapes/square.py -->

```{.python notest}
def area(side):
    return side * side
```

<!-- file: measure.py -->

```{.python notest}
from shapes.circle import area as circle_area
from shapes.square import area as square_area

print(round(circle_area(1), 4))
print(square_area(3))
```

<!-- run: measure.py -->

```text
3.1416
9
```

Both modules call their function `area` and nothing collides, because the
import line says which `area` it means. `as` is doing real work here: without
it the second import would quietly replace the first.

`__init__.py` can be empty, and this one is a single line of description.
Python can import a folder that has no `__init__.py` at all, but putting one
in is what everybody does: it says the folder is a package on purpose, and it
is where a package puts anything it wants to run as it loads.

## Common mistakes

### Mistake 1: importing the module, then forgetting the dot

```{.python notest}
import math

print(sqrt(16))
```

```text
NameError: name 'sqrt' is not defined
```

`import math` put one name in your file and that name was `math`. `sqrt` is
still inside the module, and nothing went wrong with the import.

> **Fix:** `math.sqrt(16)`, or `from math import sqrt` if you would rather
> write it bare. More causes on
> [`NameError: name 'x' is not defined`](../errors/nameerror.md).

### Mistake 2: a typo in the module name

```{.python notest}
import maths

print(maths.sqrt(16))
```

```text
ModuleNotFoundError: No module named 'maths'
```

It is `math`, with no `s`. The second line never ran: an import that fails
stops the file where it stands.

> **Fix:** check the spelling first. If the spelling is right, the module is
> not installed, which is a different problem with
> [its own page](../errors/modulenotfounderror.md).

### Mistake 3: the module is there, the name is not

```{.python notest}
from math import sqrtt

print(sqrtt(16))
```

```text
ImportError: cannot import name 'sqrtt' from 'math'
```

Python prints more after that, in brackets: where it looked. That part names
a file on your machine and is worded differently on 3.12 and 3.14, so the
quote above stops before it.

> **Fix:** `from math import sqrt`. `dir()` lists what a module really has,
> and 3.12 and later guess the near miss for you in the same message.

```python
import math

print("sqrt" in dir(math))  # -> True
```

### Mistake 4: naming your own file after a module Python already has

Save a file as `random.py`, then write `import random` in a file next to it,
and you get your own file rather than the real module. What follows looks
like the standard library is broken, and it costs people an afternoon.

> **Fix:** name your files after what they do, so `dice_game.py` rather than
> `random.py`. The message and the two steps out of it are on
> [`AttributeError: module 'x' has no attribute 'y'`](../errors/attributeerror-module.md).

### Mistake 5: taking names out of a module without looking

```python
print(pow(2, 10))  # -> 1024
```

That `pow` is the one Python hands you for free, and with whole numbers
going in it gives a whole number back. Now import a different one:

```python
from math import pow

print(pow(2, 10))  # -> 1024.0
```

Same call, different answer, because `pow` is an ordinary name and the import
took it. `from math import *` does that with every name in the module at
once, and then nothing in your file says where any of them came from.

> **Fix:** `import math` and write `math.pow`. When you do want a name bare,
> name it, one at a time, so the import line stays a list of what you took.

## Exercises

The two that ask for code also live in
`lessons/02-intermediate/13_modules/`.

**1. Predict.** What does this print?

```python
from math import floor

print(floor(2.9))
print(floor(-2.9))
```

<details markdown>
<summary>Answer</summary>

```text
2
-3
```

`floor` goes down, and down from -2.9 is -3. It is not the same as dropping
the decimals.

</details>

**2. Fix it.** This should print the square root of 81.

```{.python notest}
import math

print(sqrt(81))
```

```text
NameError: name 'sqrt' is not defined
```

<details markdown>
<summary>Answer</summary>

`import math` gives you `math`, so the name is `math.sqrt`.

```python
import math

print(math.sqrt(81))  # -> 9.0
```

Taking the name out of the module works too, and then the call is the one
that was written:

```python
from math import sqrt

print(sqrt(81))  # -> 9.0
```

</details>

**3. Put it in order.** These lines print the average of three numbers.
They're scrambled.

```{.python notest}
print(mean(scores))
scores = [10, 20, 30]
from statistics import mean
```

<details markdown>
<summary>Answer</summary>

```python
from statistics import mean

scores = [10, 20, 30]

print(mean(scores))  # -> 20
```

The import goes first. It is the line that has to have happened before the
others mean anything, which is why imports live at the top of a file.

</details>

**4. Write it.** Print the square root of 2, rounded to three decimal places.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
import math

print(round(math.sqrt(2), 3))  # -> 1.414
```

</details>

**5. Extend it.** Add a `shout` function to `greetings.py` that gives the
greeting back in capitals, and print both greetings from `party.py`. This one
is two files, so it needs a folder on your machine rather than a box on the
page.

<details markdown>
<summary>Solution</summary>

<!-- file: greetings.py -->

```{.python notest}
def hello(name):
    return f"Hello, {name}!"


def shout(name):
    return f"HELLO, {name.upper()}!"
```

<!-- file: party.py -->

```{.python notest}
import greetings

print(greetings.hello("Ada"))
print(greetings.shout("Alan"))
```

<!-- run: party.py -->

```text
Hello, Ada!
HELLO, ALAN!
```

</details>

## Recap

- A module is a `.py` file. Importing one runs it, the first time, and gives
  you a name for it.
- `import math` gives you `math` and nothing else, so what is inside stays
  behind the dot.
- `from math import sqrt` lifts one name out, and from then on it is yours to
  lose.
- `as` renames anything you import, on the way in.
- A package is a folder of modules, and the dots in the import line follow
  the folders.
- `if __name__ == "__main__":` holds the lines you want when the file is run
  and not when it is imported.
- Never name one of your own files after a module Python already has.

## Next

➡️ Next: **14 · Files & paths**, where a program starts reading and writing
files of its own. Not written yet. Until then, there's the
[Stage 2 overview](index.md).
