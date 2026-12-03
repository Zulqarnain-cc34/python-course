# 05 · Booleans & conditionals

> **In one sentence:** A comparison answers a question with `True` or `False`,
> and `if` uses that answer to decide which lines run.

## Warm-up

Three from the lessons before this one.

**1.** What does `input()` hand back when someone types `30`?

<details markdown>
<summary>Answer</summary>

The text `"30"`, not the number `30`. This lesson is where that starts
causing real trouble, because comparing text to a number fails.

</details>

**2.** What does `print("3" * 2)` show?

<details markdown>
<summary>Answer</summary>

`33`. Multiplying text repeats it.

</details>

**3.** What does `print(f"{0.5:.0%}")` show?

<details markdown>
<summary>Answer</summary>

`50%`. The format spec turns the fraction into a percentage.

</details>

## What & why

Everything so far has run straight down the page. Every line, every time, in
order. A program that can't choose can't do very much.

A **boolean** is a type with exactly two values, `True` and `False`. You
rarely type them yourself. You get them by asking a question:

- `==` equal to, `!=` not equal to
- `<` less than, `>` greater than, `<=` and `>=` for "or equal to"

Then `if` takes one of those answers and runs a block only when it's `True`.
Two bits of punctuation carry the whole structure: a **colon** ends the `if`
line, and the lines that belong to it are **indented** underneath. The indent
is not decoration. It's how Python knows where the block stops.

The one to be careful about is `=` against `==`. One `=` assigns, pointing a
name at a value. Two `==` asks a question. They look nearly the same and mean
completely different things, which is mistake 1 below.

## Syntax

```python
age = 20

if age >= 18:
    print("Old enough")  # -> Old enough
```

## Worked examples

### Example 1: a comparison is a value

Comparisons aren't special syntax that only works inside `if`. Each one is an
expression that produces a boolean, and you can print it.

```python
print(5 > 3)  # -> True
print(5 == 3)  # -> False
print(5 != 3)  # -> True
print(type(5 > 3))  # -> <class 'bool'>
print("Ada" == "ada")  # -> False
```

That last one catches people. Comparing text is exact: capital letters count.

### Example 2: predict this one

Work out which line prints before you run it.

```python
mark = 72

if mark >= 80:
    print("distinction")
elif mark >= 60:
    print("pass")
elif mark >= 40:
    print("borderline")
else:
    print("fail")
```

<details markdown>
<summary>What it prints</summary>

```text
pass
```

`elif` is checked only when everything above it was `False`, and the whole
thing stops at the first match. `mark >= 40` is true as well, but Python never
reaches it. That's why the order of an `elif` ladder matters: write the
narrowest test first, or a wider one above will swallow it.

</details>

### Example 3: asking two things at once

```python
age = 20

print(age >= 18 and age < 65)  # -> True
print(18 <= age < 65)  # -> True
print(age < 18 or age >= 65)  # -> False
print(not age >= 18)  # -> False
```

`and` needs both sides true, `or` needs one, `not` flips the answer. The
second line is a chained comparison, which Python allows and most languages
don't. It reads the way it would on paper and means exactly the same as the
first.

### Example 4: a program that decides

Lesson 04's `input()`, with a choice on the end.

```python
age = int(input("How old are you? "))

if age >= 18:
    print("You can vote.")  # -> e.g. You can vote.
else:
    print(f"Not yet, {18 - age} to go.")
```

`int()` matters here and not only for tidiness. Without it, `age` is text and
the comparison fails outright, which is mistake 4.

## Common mistakes

### Mistake 1: one `=` where two were meant

```{.python notest}
x = 5
if x = 5:
    print("yes")
```

```text
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

This is the one lesson 01 promised to come back to. `if x = 5:` asks Python to
assign in the middle of a question, which isn't a thing, and the error message
tells you exactly what you meant.

> **Fix:** `if x == 5:`.

### Mistake 2: no colon

```{.python notest}
x = 5
if x > 3
    print("bigger")
```

```text
SyntaxError: expected ':'
```

> **Fix:** end the `if` line with a colon. The same goes for `elif` and
> `else`.

### Mistake 3: nothing indented underneath

```{.python notest}
x = 5
if x > 3:
print("bigger")
```

```text
IndentationError: expected an indented block after 'if' statement on line 2
```

The colon promises a block and the next line has to deliver one. See
[IndentationError](../errors/indentationerror.md) for the other shapes this
takes.

> **Fix:** indent the body, four spaces by convention.

### Mistake 4: comparing text to a number

```{.python notest}
age = input("Age? ")
print(age > 18)
```

```text
TypeError: '>' not supported between instances of 'str' and 'int'
```

Straight out of lesson 04: `input()` gives text, and Python refuses to guess
whether `"30"` should be read as a number or compared letter by letter.

> **Fix:** convert first. `age = int(input("Age? "))`.

### Mistake 5: an `or` that is always true

This one is worse than an error, because it runs.

```python
answer = "n"

if answer == "y" or "Y":
    print("treated as yes")  # -> treated as yes
```

It looks like "is answer y or Y" and it isn't. Python reads it as
`(answer == "y") or ("Y")`. The first half is false, so `or` hands back the
second half, which is the string `"Y"` itself, and a non-empty string counts
as true. The branch runs whatever `answer` is, as the `n` above shows.

> **Fix:** say what you're comparing, both times.
> `answer == "y" or answer == "Y"`.

## Exercises

The two that ask for code also live in `lessons/01-beginner/05_conditionals/`.

**1. Predict.** What does this print?

```python
temp = 15

if temp > 30:
    print("hot")
elif temp > 20:
    print("warm")
elif temp > 10:
    print("mild")
else:
    print("cold")

print("done")
```

<details markdown>
<summary>Answer</summary>

```text
mild
done
```

Only one branch of the ladder runs. `print("done")` isn't indented, so it
isn't part of the `if` at all and runs either way.

</details>

**2. Fix it.** This should say whether someone is old enough. It fails.

```{.python notest}
age = input("Age? ")
if age >= 18
    print("Old enough")
```

```text
SyntaxError: expected ':'
```

<details markdown>
<summary>Answer</summary>

Two faults, and the colon is only the one Python reached first. Fixing it
reveals the second: `age` is text, so the comparison would raise a
`TypeError`.

```python
age = int(input("Age? "))

if age >= 18:
    print("Old enough")  # -> e.g. Old enough
```

</details>

**3. Put it in order.** These lines ask for a password and say whether it's
long enough. They're scrambled.

```{.python notest}
    print("Long enough")
password = input("Choose a password: ")
if len(password) >= 8:
else:
    print("Too short, 8 characters minimum")
```

<details markdown>
<summary>Answer</summary>

```python
password = input("Choose a password: ")

if len(password) >= 8:
    print("Long enough")
else:
    print("Too short, 8 characters minimum")  # -> e.g. Too short, 8 characters minimum
```

`if` first, then its indented body, then `else` back at the outer level with
its own body. `len()` is from lesson 03.

</details>

**4. Write it.** Ask for a number and print whether it's even or odd. Lesson
02's `%` gives you the remainder, and an even number leaves `0` when divided
by 2.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
number = int(input("A number: "))

if number % 2 == 0:
    print(f"{number} is even")  # -> e.g. 42 is even
else:
    print(f"{number} is odd")
```

`number % 2` is the remainder after dividing by two, so comparing it to `0` is
the whole test.

</details>

**5. Extend it.** Ask for a mark out of 100 and print a grade: `A` for 70 or
more, `B` for 60 or more, `C` for 50 or more, otherwise `fail`.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
mark = int(input("Mark out of 100? "))

if mark >= 70:
    print("A")
elif mark >= 60:
    print("B")
elif mark >= 50:
    print("C")
else:
    print("fail")  # -> e.g. fail
```

Highest first. Starting with `mark >= 50` would hand an `A` student a `C`,
because the ladder stops at the first test that passes.

</details>

## My notes

<!--
Yours to write. What clicked, what didn't, what you'd tell yourself.
-->

- *(to be written)*

## Recap

- A comparison is an expression that produces `True` or `False`, and you can
  print one on its own.
- `==` asks, `=` assigns. Confusing them is a `SyntaxError` inside an `if`.
- An `if` line ends with a colon, and its block is indented underneath.
- `elif` is only reached when everything above it was false, and the ladder
  stops at the first match, so order matters.
- `and` needs both sides, `or` needs one, `not` flips it. `18 <= age < 65`
  chains two comparisons into one.
- Compare like with like. `input()` gives text, so convert before comparing.

## Next

➡️ Next: **06 · Loops**, where a program repeats work without you writing it
out twice. Not written yet. Until then, there's the
[Stage 1 overview](index.md).
