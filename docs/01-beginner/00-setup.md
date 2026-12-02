# 00 · Setup & running Python

> **In one sentence:** Get Python onto your machine, then run code a line at a
> time in the shell or all at once from a file.

## What & why

Python is a language, and it's also a program. You write the words, the
program reads them and does what they say. That program is called the
interpreter, and it's the thing you install.

It starts at the top of your file and works down, one line at a time. It never
skims ahead to check the rest. That's why a mistake on line 40 sits there
quietly until the program reaches line 40.

There are three ways to hand it code. You'll use the first two constantly, and
the third one is sitting on this page.

| Way | Good for | Needs an install? | Keeps your work? |
|---|---|---|---|
| **Interactive shell** (the REPL) | trying one idea, checking what something does | yes | no |
| **A script** (a `.py` file) | anything you want to keep, re-run, or share | yes | yes |
| **The Run button below any example here** | reading this course without stopping to set up | no | no |

Everything after this lesson assumes you can type something, run it, and look
at what happened. So that loop comes first.

## Syntax

The shortest useful Python program is one line:

```python
print("Hello, world!")  # -> Hello, world!
```

`print(...)` puts something on the screen. The brackets hold what to show, and
the quotes mark where the text starts and stops.

> **Try it now:** press **Run** under that block. Python starts up inside your
> browser and prints `Hello, world!` underneath. Press **Edit** first if you
> want to change the message. Nothing gets installed, and nothing you type
> leaves your machine. Every example here works like that, the broken ones
> further down included. Those are meant to fail, and watching them fail is
> the point.

So you can read the whole course without installing anything. Installing is
still worth doing, because a browser tab won't keep your work, and you'll want
Python the first time you write something of your own.

## Worked examples

### Example 1: the interactive shell

Type `python3` in a terminal and you get a `>>>` prompt that answers back.
People call it the REPL, short for read, evaluate, print, loop.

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

Notice that `2 + 3` printed `5` without being asked. The shell shows you the
value of whatever you type. `Ctrl-D` gets you out, or type `exit()`.

> **Note:** On Windows the command is usually `py` or `python`. On macOS and
> Linux it's `python3`. If you've set this repo up with `uv`, then
> `uv run python` always picks the right version.

### Example 2: your first script

Save this as `hello.py`:

```python
print("Hello, world!")  # -> Hello, world!
print("This file ran top to bottom.")  # -> This file ran top to bottom.
```

Then run it from the folder you saved it in:

```text
$ python3 hello.py
Hello, world!
This file ran top to bottom.
```

Call the file whatever you like. The `.py` on the end is the part that matters.

### Example 3: a script only shows what you print

Here's the one real difference between the shell and a file. The shell prints
every value it sees. A script says nothing unless you tell it to.

```python
2 + 3  # in a script: calculated, then thrown away. Nothing appears.
print(2 + 3)  # -> 5
```

### Example 4: asking Python about itself

Useful when a lesson needs a recent version:

```python
import sys

print(sys.version_info >= (3, 12))  # -> True
print(sys.version.split()[0])  # -> e.g. 3.14.10
```

`import sys` pulls in a toolbox that ships with Python. `sys.version_info`
hands you the version as numbers you can compare.

## Common mistakes

### Mistake 1: `python` is not the Python you think

```text
$ python hello.py
command not found: python
```

On plenty of systems `python` either doesn't exist or points at some ancient
version, while `python3` is the real one.

> **Fix:** `python3 hello.py` on macOS and Linux, `py hello.py` on Windows.
> Inside this project, `uv run python hello.py` uses the version the course
> was written for. If you're stuck on this and want to carry on reading, the
> **Run** button needs no command at all.

### Mistake 2: writing `print` without brackets

```{.python notest}
print "Hello, world!"
```

That's Python 2, which has been dead since 2020. Python 3 answers with
`SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?`

> **Fix:** `print("Hello, world!")`. `print` is an ordinary function now, so it
> always takes brackets.

### Mistake 3: a stray space at the start of a line

```{.python notest}
 print("Hello, world!")
```

Indentation is how Python knows which lines sit inside an `if` or a loop. Put a
space where nothing expects one and the line stops making sense to it:
`IndentationError: unexpected indent`.

> **Fix:** start top-level lines hard against the left margin.

### Mistake 4: naming your file after something Python owns

Save a file as `random.py`, write `import random`, and Python finds your file
before the real one. Then it complains about a function you know exists:

```text
AttributeError: module 'random' has no attribute 'randint' (consider renaming
'/home/you/random.py' since it has the same name as the standard library
module named 'random' and prevents importing that standard library module)
```

Python 3.12 and later add that hint in brackets with the filename in it. Older
versions print the first line and leave you to work it out, which is how this
one earned its reputation.

> **Fix:** name files after what they do (`guessing_game.py`), not after
> modules you want to import.

## Exercises

The same exercises live in `lessons/01-beginner/00_setup/` if you'd rather work
in an editor.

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

In the REPL you can drop the `print` and just type `60 * 24 * 7`.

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
`True` or `False` for whether it's at least 3.12.

<details markdown>
<summary>Solution</summary>

```python
import sys

print(sys.version.split()[0])  # -> e.g. 3.14.10
print(sys.version_info >= (3, 12))  # -> True
```

</details>

**5. Read a traceback on purpose.** Run a script containing only
`print(hello)`, with no quotes. Read the error from the bottom up: what does
the last line tell you, and which line number does it blame?

<details markdown>
<summary>Solution</summary>

```text
Traceback (most recent call last):
  File "/home/you/oops.py", line 1, in <module>
    print(hello)
          ^^^^^
NameError: name 'hello' is not defined. Did you mean: 'help'?
```

The last line is the actual problem. Without quotes, `hello` isn't text, it's
a name, and Python has never been given anything to call `hello`. The lines
above say where it happened, and the `^^^^^` points at the exact part it
choked on. Python also guesses at a name you might have meant. Here it picked
`help`, a real built-in function and not even close to what you wanted, so
treat the guess as a hint rather than an answer.

</details>

## My notes

<!--
A draft from the session this lesson was written in. Replace it with your own.
-->

- Splitting "the language" from "the interpreter" helped more than I expected.
  Most of the errors you hit early on are the interpreter complaining about
  something it can't read, not Python being strange.
- This machine has Python 3.14, but the course pins 3.12 in `.python-version`,
  so `uv run python` is the one that counts here, not whatever `python3`
  happens to be.
- The shell echoing values while a script stays silent caught me out years ago.
  It's the first thing I'd warn a beginner about.

## Recap

- Python is both the language and the program that runs it, one line at a
  time, top to bottom.
- `python3` on its own opens the shell. `python3 hello.py` runs a file. On
  Windows that's `py`.
- The shell shows every value. A script shows only what you `print`.
- `print("text")` needs its brackets and its quotes, and top-level lines start
  at the left margin.
- `import sys`, then `sys.version_info`, tells you which Python you're on.

## Next

➡️ Next: **01 · Variables & types**, naming values so you can use them again.
Not written yet. Until then, there's the [Stage 1 overview](index.md).
