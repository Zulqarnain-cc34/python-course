# 07 · Functions

> **In one sentence:** A function gives a piece of work a name, so you can run
> it again by writing that name instead of copying the work out a second time.

## Warm-up

<!-- draws on: 04, 05, 06 -->

Three from the lessons before this one.

**1.** A loop adds numbers into `total`. Does `total = 0` go before the loop or
inside it?

<details markdown>
<summary>Answer</summary>

Before. Inside, it would be reset to zero on every pass and the total would
never build up. This lesson takes that whole pattern and gives it a name.

</details>

**2.** A line ends with a colon. What does Python expect next?

<details markdown>
<summary>Answer</summary>

An indented block. `if` and `for` both work that way, and `def` is the third
line of the same kind.

</details>

**3.** Someone types `7` at an `input()`. What do you have to do before adding
1 to it?

<details markdown>
<summary>Answer</summary>

Convert it, with `int()`. It arrives as the text `"7"`, and `"7" + 1` is an
error.

</details>

## What & why

[Lesson 06](06-loops.md) ended with a loop that totals the numbers up to a limit. Suppose you
need that total twice, for two different limits. With what you have so far, you
copy the loop out and change one number. Need it three times and you have three
copies, each of which can be edited wrongly on its own.

A function is the fix. It lets you write the work down once, under a name, and
then run it by that name as often as you like.

Three things to get straight, and the third is the one that catches everyone:

- **`def` writes the work down. It does not run it.** Running it is a separate
  act, called *calling* it, and it needs brackets: `total_to(5)`.
- **Values you hand in are arguments; the names that catch them are
  parameters.** They are matched by position, so the order you write them in
  is the order they arrive in.
- **`return` hands a value back to whoever called. `print` puts it on the
  screen.** They are not the same thing, and mixing them up is the single most
  common mistake with functions.

That last one is worth saying twice. A function that prints has shown you
something; a function that returns has *given* you something, which you can
then store, add to, or print later. Lesson 12 goes properly into which names a
function can see from inside; for now, the names it makes are its own.

## Syntax

```python
def greet(name):
    print(f"Hello, {name}")


greet("Ada")
```

<details markdown>
<summary>What it prints</summary>

```text
Hello, Ada
```

The `def` line names it and lists what it needs. The indented block is the
work. The last line is the call, and without it nothing happens at all.

</details>

## Worked examples

### Example 1: naming a piece of work

A function needs no parameters at all if the work is always the same.

```python
def rule():
    print("-" * 20)


rule()
print("Totals")
rule()
```

<details markdown>
<summary>What it prints</summary>

```text
--------------------
Totals
--------------------
```

The brackets are empty because it needs nothing handed in, but they are still
there, in the definition and in both calls. `rule` without them does not run
it.

</details>

### Example 2: predict this one

The arguments arrive in the order you write them. Decide what both lines print
before you run it.

```python
def divide(top, bottom):
    print(top / bottom)


divide(10, 2)
divide(2, 10)
```

<details markdown>
<summary>What it prints</summary>

```text
5.0
0.2
```

The same two numbers, the same function, a different answer, because `top`
caught 10 the first time and 2 the second. Nothing about the names `top` and
`bottom` makes Python put the bigger one on top. Position is all there is.

</details>

### Example 3: returning against printing

This is the example to come back to when a function "doesn't work".

```python
def doubled(number):
    return number * 2


print(doubled(5))  # -> 10

answer = doubled(5)
print(answer + 1)  # -> 11
```

`doubled` hands the number back, so the call can be used anywhere a number
can: printed, stored under a name, added to. Now the printing version:

```python
def shown_doubled(number):
    print(number * 2)


answer = shown_doubled(5)  # -> 10
print(answer)  # -> None
```

The 10 appears, so it looks like it worked. But `answer` is `None`, because
the function never handed anything back. `None` is Python's word for no value
at all, and it is what every function returns when you do not say otherwise.

Printing is for the person reading the screen. Returning is for the rest of
your program.

### Example 4: a parameter with a value ready

Give a parameter a value in the `def` line and the caller can leave it out.

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}")


greet("Ada")  # -> Hello, Ada
greet("Alan", "Good evening")  # -> Good evening, Alan
```

The one with a ready value goes last, after the ones that have none. That
ordering is a rule, not a convention: Python needs to know which arguments the
positions belong to.

### Example 5: the loop from lesson 06, with a name on it

```python
def total_to(limit):
    total = 0
    for number in range(1, limit + 1):
        total = total + number
    return total


for n in range(1, 5):
    print(n, total_to(n))
```

<details markdown>
<summary>What it prints</summary>

```text
1 1
2 3
3 6
4 10
```

This is the payoff. The accumulator is written once, and the loop at the
bottom calls it four times with four different limits. Without a function
that is four copies of the same five lines.

</details>

## Common mistakes

### Mistake 1: defined, never called

```python
def greet(name):
    print(f"Hello, {name}")
```

Press Run. Nothing happens, and there is no error either, which is what makes
this one confusing. `def` only writes the work down.

> **Fix:** add a call. `greet("Ada")`.

### Mistake 2: calling it without the brackets

```{.python notest}
def greet(name):
    print(f"Hello, {name}")

print(greet)
```

```text
<function greet at 0x7f2a1c0d4e00>
```

The long number is an address in memory and will be different every time, so
do not read anything into it. The point is that `greet` is the function
itself, while `greet("Ada")` is the result of running it.

> **Fix:** `greet("Ada")`.

### Mistake 3: the wrong number of arguments

```{.python notest}
def greet(name):
    print(f"Hello, {name}")

greet()
```

```text
TypeError: greet() missing 1 required positional argument: 'name'
```

The `def` line promised one value and the call handed over none. Too many is
its own message, `takes 1 positional argument but 2 were given`, and means
the same kind of thing.

> **Fix:** hand in what the `def` line asks for.

### Mistake 4: printing where you needed to return

```{.python notest}
def doubled(number):
    print(number * 2)

print(doubled(5) + 1)
```

```text
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

Example 3 again, now as an error instead of a surprise. The function printed
`10` and handed back `None`, and `None + 1` has no meaning.

> **Fix:** `return number * 2`.

### Mistake 5: reaching for a name the function made

```{.python notest}
def total_to(limit):
    total = 0
    for number in range(1, limit + 1):
        total = total + number
    return total

total_to(5)
print(total)
```

```text
NameError: name 'total' is not defined
```

`total` belongs to the function. It exists while the function runs and is gone
afterwards, so the last line is asking for a name that is not there. Lesson 12
is where this gets its proper treatment.

> **Fix:** catch what the function hands back. `print(total_to(5))`.

## Exercises

The two that ask for code also live in `lessons/01-beginner/07_functions/`.

**1. Predict.** What does this print?

```python
def add(a, b):
    return a + b


print(add(2, 3))
print(add("2", "3"))
```

<details markdown>
<summary>Answer</summary>

```text
5
23
```

The function never said what kind of thing `a` and `b` are. With numbers `+`
adds, with text it joins, and the function goes along with whichever it is
handed.

</details>

**2. Fix it.** This should print a greeting. It fails.

```{.python notest}
def greet(name)
    print(f"Hello, {name}")

greet("Ada")
```

```text
SyntaxError: expected ':'
```

<details markdown>
<summary>Answer</summary>

The `def` line needs a colon, the same as an `if` or a `for`.

```python
def greet(name):
    print(f"Hello, {name}")


greet("Ada")  # -> Hello, Ada
```

</details>

**3. Put it in order.** These lines define a function that gives back the
bigger of two numbers, then print the result. They're scrambled.

```{.python notest}
    return b
print(bigger(3, 9))
def bigger(a, b):
    if a > b:
        return a
```

<details markdown>
<summary>Answer</summary>

```python
def bigger(a, b):
    if a > b:
        return a
    return b


print(bigger(3, 9))  # -> 9
```

The `def` line first, then its body, then the call. `return a` ends the
function immediately when `a` is bigger, so the last line only runs when it
isn't, which is why no `else` is needed.

</details>

**4. Write it.** Write a function called `area` that takes a width and a
height and hands back the area. Print the area of a 3 by 4 rectangle.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
def area(width, height):
    return width * height


print(area(3, 4))  # -> 12
```

`return`, not `print`, so the answer can be used for something later.

</details>

**5. Extend it.** Write a function that takes a number of pence and hands back
a string like `£4.50`. Ask for an amount and print it.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
def as_money(pence):
    return f"£{pence / 100:.2f}"


amount = int(input("How many pence? "))
print(as_money(amount))  # -> e.g. £0.42
```

The formatting lives in one place now. Every part of the program that shows
money can call this, and changing how money looks is one edit.

</details>

## Recap

- `def name(parameters):` writes the work down. Calling it, with brackets,
  runs it.
- Arguments are matched to parameters by position, so order matters.
- `return` hands a value back; `print` puts it on the screen. A function
  with no `return` hands back `None`.
- A parameter can carry a ready value, and those go last in the `def` line.
- Names made inside a function belong to it and are gone when it finishes.
- The point is writing a piece of work once and calling it as often as you
  need.

## Next

➡️ Next: [08 · Lists](08-lists.md), where many values get to live under one
name, and a function finally has something more interesting than a number to
be handed.
