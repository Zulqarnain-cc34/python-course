# 00 · Setup & running Python

> **In one sentence:** Get Python onto your machine, then run code either one
> line at a time in the interactive shell or all at once from a `.py` file.

## What & why

Python is two things at the same time: a **language** (the words and rules you
write) and a **program** that reads what you wrote and does it. That program is
called the *interpreter*, and it is what you install.

Think of it like a cook following a recipe. You write the steps; the
interpreter reads step one, does it, reads step two, does it, and stops at the
end — or stops early and complains if a step makes no sense. It never reads
ahead to check the whole recipe first, which is why a mistake halfway down a
file only shows up once the program gets there.

There are three ways to hand it your steps. You will use the first two
constantly; the third is sitting on this page.

| Way | Good for | Needs an install? | Keeps your work? |
|---|---|---|---|
| **Interactive shell** (the REPL) | trying one idea, checking what something does | yes | no |
| **A script** (a `.py` file) | anything you want to keep, re-run, or share | yes | yes |
| **The Run button below any example here** | reading this course without stopping to set up | no | no |

Why this lesson exists: you cannot learn a language you cannot run. Everything
after this is "write a little, run it, look at what happened" — so the loop
needs to work before the ideas can land.

## Syntax

The smallest useful Python program is one line:

```python
print("Hello, world!")  # -> Hello, world!
```

`print(...)` shows something on the screen. The round brackets hold what to
show; the quotes mark where the text starts and ends.

> **Try it now:** press **Run** under that block. A real Python interpreter
> starts in your browser and prints `Hello, world!` below the code. Press
> **Edit** first if you want to change the message. Nothing is installed and
> nothing leaves your machine. Every example in this course works that way,
> including the broken ones further down, where seeing the error is the point.

That makes the rest of this lesson optional for *reading* the course, and
still worth doing: a browser tab cannot keep your work, and you will want
Python on your machine the moment you write something of your own.

## Worked examples

### Example 1: the interactive shell

Type `python3` in a terminal and you get a prompt (`>>>`) that answers back.
This is the REPL — read, evaluate, print, loop.

```text
$ python3
Python 3.14.10 (main, Nov  4 2026, 18:21:50) [GCC 16.2.1 20260810] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> 2 + 3
5
>>> name = "Ada"
>>> name.upper()
'ADA'
>>> exit()
```

Notice that `2 + 3` printed `5` without being asked. The shell shows the value
of whatever you type. Press `Ctrl-D` (or type `exit()`) to leave.

> **Note:** On Windows the command is usually `py` or `python`; on macOS and
> Linux it is `python3`. If this repo is set up with `uv`, `uv run python`
> always gives you the right version.

### Example 2: your first script

Put this in a file called `hello.py`:

```python
print("Hello, world!")  # -> Hello, world!
print("This file ran top to bottom.")  # -> This file ran top to bottom.
```

Then run it from the terminal, in the folder where you saved it:

```text
$ python3 hello.py
Hello, world!
This file ran top to bottom.
```

The file name is yours to choose; the `.py` ending is what marks it as Python.

### Example 3: a script only shows what you print

This is the one real difference between the two ways of running code. The
shell echoes every value; a script says nothing unless you tell it to.

```python
2 + 3  # in a script: calculated, then thrown away. Nothing appears.
print(2 + 3)  # -> 5
```

### Example 4: asking Python about itself

Python can tell you which version is running, which is handy when a lesson
needs a recent one.

```python
import sys

print(sys.version_info >= (3, 12))  # -> True
print(sys.version.split()[0])  # -> e.g. 3.14.10
```

`import sys` loads a toolbox that comes with Python; `sys.version_info` is the
version as comparable numbers.

## Common mistakes

### Mistake 1: `python` is not the Python you think

```text
$ python hello.py
command not found: python
```

On many systems `python` either doesn't exist or points at an old version,
while `python3` is the real one.

> **Fix:** use `python3 hello.py` (macOS/Linux) or `py hello.py` (Windows).
> Inside this project, `uv run python hello.py` uses the version the course
> was written for. If you are stuck on this and want to keep learning in the
> meantime, the **Run** button on every example needs no command at all.

### Mistake 2: writing `print` without brackets

```{.python notest}
print "Hello, world!"
```

This is Python 2 syntax, dead since 2020. Python 3 answers with
`SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?`

> **Fix:** `print("Hello, world!")` — `print` is a function, so it always takes
> brackets.

### Mistake 3: a stray space at the start of a line

```{.python notest}
 print("Hello, world!")
```

Python uses indentation to show which lines belong inside something else, so a
space where nothing is expected is an error, not a style choice:
`IndentationError: unexpected indent`.

> **Fix:** start top-level lines hard against the left margin.

### Mistake 4: naming your file after something Python owns

If you save a file as `random.py` and then write `import random`, Python finds
*your* file first and the real toolbox disappears, with an `AttributeError`
about a function that obviously exists:

```text
AttributeError: module 'random' has no attribute 'randint' (consider renaming
'/home/you/random.py' since it has the same name as the standard library
module named 'random' and prevents importing that standard library module)
```

Python 3.12 and later add that parenthetical hint naming the guilty file. On
older versions you get the first line only, which is where this mistake earned
its reputation.

> **Fix:** name files after what they do (`guessing_game.py`), not after
> modules you intend to import.

## Exercises

Exercise stubs and solutions also live in
`lessons/01-beginner/00_setup/`, so you can run them in an editor.

**1. Say hello.** Write a script that prints a greeting with your own name in
it, and run it from the terminal.

<details markdown>
<summary>Solution</summary>

```python
print("Hello, Ada!")  # -> Hello, Ada!
```

</details>

**2. Use the shell as a calculator.** Open the REPL and work out how many
minutes there are in a week, without typing the answer yourself.

<details markdown>
<summary>Solution</summary>

```python
print(60 * 24 * 7)  # -> 10080
```

In the REPL you can leave out `print` and just type `60 * 24 * 7`.

</details>

**3. Three lines, one file.** Write a script that prints three lines: your
name, your favourite language, and the number `7` doubled.

<details markdown>
<summary>Solution</summary>

```python
print("Ada")  # -> Ada
print("Python")  # -> Python
print(7 * 2)  # -> 14
```

</details>

**4. Check your version from code.** Print your Python version, then print
`True` or `False` for whether it is at least 3.12.

<details markdown>
<summary>Solution</summary>

```python
import sys

print(sys.version.split()[0])  # -> e.g. 3.14.10
print(sys.version_info >= (3, 12))  # -> True
```

</details>

**5. Read a traceback on purpose.** Run a script containing only
`print(hello)` (no quotes). Read the error from the bottom up: what does the
last line tell you, and which line number does it blame?

<details markdown>
<summary>Solution</summary>

```text
Traceback (most recent call last):
  File "/home/you/oops.py", line 1, in <module>
    print(hello)
          ^^^^^
NameError: name 'hello' is not defined. Did you mean: 'help'?
```

The last line is the actual problem (`hello` is not a name Python knows,
because the quotes are missing); the lines above it say where it happened,
and the `^^^^^` marks the exact part it choked on. Python even guesses at a
name you might have meant — here `help`, which is a real built-in. Always
read a traceback from the bottom.

</details>

## My notes

<!--
Drafted from this session's setup — replace or reword this in your own voice.
-->

- The split between "the language" and "the interpreter" is worth holding on
  to: most early error messages are the interpreter complaining, not the
  language being strange.
- I have Python 3.14 on this machine, but the course is pinned to 3.12 in
  `.python-version` so examples stay honest for anyone on an older install.
  `uv run python` is the version that matters here, not whatever `python3`
  happens to be.
- The REPL echoing values but a script staying silent caught me out years ago
  and is the first thing I would tell a beginner.

## Recap

- Python is the language *and* the interpreter program that runs it, one line
  at a time, top to bottom.
- `python3` (or `py`, or `uv run python`) with no arguments opens the
  interactive shell; with a file name it runs that file.
- The shell shows every value; a script shows only what you `print`.
- `print("text")` needs brackets and quotes; top-level lines start at the left
  margin.
- `import sys` then `sys.version_info` tells you which Python you are on.

## Next

➡️ Next: **01 · Variables & types** — naming values so you can use them again.
Not written yet; meanwhile, see the [Stage 1 overview](index.md).
