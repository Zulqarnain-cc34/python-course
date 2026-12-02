# 01 · Variables & types

> **In one sentence:** A variable is a name you stick on a value so you can
> use it again, and every value has a type that decides what you can do
> with it.

## Warm-up

Three from [lesson 00](00-setup.md). Answer them before you look.

**1.** In the shell you type `2 + 3` and see `5`. You put the same line in a
file and run it. What appears?

<details markdown>
<summary>Answer</summary>

Nothing. The shell shows you the value of whatever you type. A file shows
only what you `print`.

</details>

**2.** A line starts with a space that nothing asked for. What's the error
called?

<details markdown>
<summary>Answer</summary>

`IndentationError: unexpected indent`.

</details>

**3.** Which command runs `hello.py` on macOS or Linux?

<details markdown>
<summary>Answer</summary>

`python3 hello.py`. On Windows it's usually `py hello.py`.

</details>

## What & why

So far every value has been thrown away the moment it was printed. A variable
keeps one, by giving it a name:

```python
name = "Ada"
print(name)  # -> Ada
print(name)  # -> Ada
```

Think of the name as a label you stick on the value, not a box you put the
value into. The value sits somewhere in memory and the name points at it.
That sounds like hair-splitting now. It stops being hair-splitting at lesson
07, when two names can point at the same list and changing one appears to
change the other.

The second thing to get straight is what the two sides of `=` are for.
`name = "Ada"` is not a statement of fact, like `x = 2` in algebra. It's an
instruction:

```text
name    =    "Ada"
 ↑            ↑
 the label    the value it goes on
```

Two separate rules come out of that, and they're worth keeping apart.

**The left side has to be a name.** That slot is the only place you say what
to call something, so Python allows only things that can be pointed somewhere
new: a name here, and later on things like `scores[0]` or `person.age`. What
it will not take is a value written out directly, which Python calls a
*literal*. Try it the other way round and the line doesn't even get to run:

```{.python notest}
5 = x
```

```text
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
```

That line asks Python to make 5 be something other than 5. Five is five.
There's nothing about it that can change. `"Ada" = name` fails for exactly
the same reason: `"Ada"` is those three letters and nothing else, and letters
can't be pointed anywhere. Only a name can.

**The right side is worked out first.** Python finds the value, then moves
the name onto the result. That's what makes a line like this work at all:

```python
a = 10
a = a + 5
print(a)  # -> 15
```

As algebra, `a = a + 5` is impossible. No number is five more than itself. As
an instruction it's ordinary, because the two sides happen at different
moments:

```text
a = a + 5
    └─ first: work out a + 5, using the 10 that a holds now, giving 15
└──── then: move the name a onto 15
```

The `a` on the right is the old value, and the `a` on the left is where the
name ends up. It's the same as adding five to a score: read what it is, add
five, write the new one back.

The third thing is types. Every value is of some type, and the type decides
what the value can do. `"30" + 1` fails, because adding a number to text isn't
a thing, while `30 + 1` is `31`. Python never guesses what you meant.

> **See it step by step:** this example is three lines, and the third one
> surprises people. Watch it run at
> [Python Tutor](https://pythontutor.com/visualize.html#code=x%20%3D%201%0Ay%20%3D%20x%0Ax%20%3D%202%0Aprint%28y%29%0A&py=3&cumulative=false),
> which draws the names and the values they point at.

## Syntax

```python
age = 30
print(age)  # -> 30
```

A name, `=`, and a value. No declaration, no type to announce, nothing to
tidy up afterwards.

## Worked examples

### Example 1: a name you can use again

```python
price = 4
print(price * 2)  # -> 8
print(price * 10)  # -> 40
print("Each one costs", price)  # -> Each one costs 4
```

Change `price = 4` to `price = 5` and press Run again. Every line that uses
it follows, which is the whole point of naming a value.

### Example 2: what happens when a name is reused

Here's the one that catches people. Decide what it prints before you run it.

```python
x = 1
y = x
x = 2
print(y)
```

<details markdown>
<summary>What it prints</summary>

```text
1
```

Line 2 points `y` at the value `x` currently has, which is `1`. Line 3 moves
the `x` label onto `2`. It doesn't reach through `y` and change anything,
because `y` was never attached to `x`. It was attached to the value.

If you predicted `2`, you were thinking of `y = x` as a promise to keep the
two in step. It isn't. It happens once, when the line runs.

</details>

### Example 3: every value has a type

`type()` tells you what you're holding.

```python
print(type(30))  # -> <class 'int'>
print(type(4.5))  # -> <class 'float'>
print(type("Ada"))  # -> <class 'str'>
print(type(True))  # -> <class 'bool'>
```

Four types cover most of what you'll write for a while: whole numbers
(`int`), numbers with a decimal point (`float`), text (`str`) and true or
false (`bool`). Lessons 02 and 03 go into numbers and text properly.

A name isn't tied to a type. Put a number on it, then put text on it, and
Python shrugs:

```python
value = 30
print(type(value))  # -> <class 'int'>
value = "thirty"
print(type(value))  # -> <class 'str'>
```

Useful, and worth being careful with. A name that holds a number in one part
of your program and text in another is a name that will catch you out.

### Example 4: names are for humans

Both of these work. Only one of them tells you anything in six months:

```python
d = 86400
print(d)  # -> 86400

seconds_per_day = 86400
print(seconds_per_day)  # -> 86400
```

Python's convention is `lower_case_with_underscores`. Names can use letters,
digits and `_`, but can't start with a digit.

## Common mistakes

### Mistake 1: writing the assignment backwards

```{.python notest}
2 = x
```

```text
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
```

Assignment has a direction. The name goes on the left, the value on the
right, always. Python even guesses what you were reaching for.

> **Fix:** `x = 2`.

### Mistake 2: using a name before it has a value

```{.python notest}
print(total)
total = 5
```

```text
NameError: name 'total' is not defined
```

Python runs top to bottom, so at line 1 the name doesn't exist yet. See
[NameError](../errors/nameerror.md) for the other three causes.

> **Fix:** assign before you use.

### Mistake 3: case matters

```{.python notest}
name = "Ada"
print(Name)
```

```text
NameError: name 'Name' is not defined. Did you mean: 'name'?
```

`name`, `Name` and `NAME` are three different names.

> **Fix:** match the spelling exactly. Python's suggestion is right this time.

### Mistake 4: naming a variable after something Python owns

```{.python notest}
print = "hello"
print("anything")
```

```text
TypeError: 'str' object is not callable
```

`print` was a function until line 1 took the name for a piece of text. Text
can't be called, so the thing you've used on every page so far stops working.
The same trap as naming a file `random.py`, one level down. Watch out for
`print`, `str`, `int`, `list`, `type`, `id`, `sum`, `max`, `min` and `input`.

> **Fix:** name it `items`, `numbers`, whatever it holds.

## Exercises

The two that ask for code also live in `lessons/01-beginner/01_variables/`.

**1. Predict.** What does this print?

```python
a = 10
b = a
a = a + 5
print(a)
print(b)
```

<details markdown>
<summary>Answer</summary>

```text
15
10
```

`b` was pointed at `10` and stayed there. `a = a + 5` works out `10 + 5`
first, then moves the `a` label onto the result.

</details>

**2. Fix it.** Two mistakes from this lesson. What does Python say about the
first one, and what are both fixes?

```{.python notest}
100 = total
print(Total)
```

<details markdown>
<summary>Answer</summary>

Python stops at line 1 with
`SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?`
A syntax error means nothing runs at all, so line 2 never gets a chance to
fail.

Both fixes: `total = 100`, then `print(total)` with a lower-case `t`.

</details>

**3. Put it in order.** These lines work out the cost of five apples at 40p
each and print it with a label. They're scrambled.

```{.python notest}
print("Total pence:", total)
price_each = 40
total = price_each * count
count = 5
```

<details markdown>
<summary>Answer</summary>

```python
price_each = 40
count = 5
total = price_each * count
print("Total pence:", total)  # -> Total pence: 200
```

Each name has to exist before the line that uses it, so the two values come
first, then the calculation, then the print.

</details>

**4. Write it.** Make three variables holding your name, your age in years,
and your height in metres. Print a sentence using all three. Then print the
type of each one.

<details markdown>
<summary>Solution</summary>

```python
name = "Ada"
age = 36
height = 1.68

print("I am", name + ",", age, "years old and", height, "metres tall")
# -> I am Ada, 36 years old and 1.68 metres tall
print(type(name))  # -> <class 'str'>
print(type(age))  # -> <class 'int'>
print(type(height))  # -> <class 'float'>
```

</details>

**5. Extend it.** Swap the values of two variables, so that `a` ends up with
what `b` had and the other way round. Print them before and after.

<details markdown>
<summary>Solution</summary>

```python
a = "first"
b = "second"
print(a, b)  # -> first second

temp = a
a = b
b = temp
print(a, b)  # -> second first
```

A third name holds one value while the other moves. Python has a shortcut for
this, `a, b = b, a`, which makes sense once tuples turn up in lesson 08.

</details>

## My notes

<!--
Yours to write. What clicked, what didn't, what you'd tell yourself.
-->

- The `=` sign held me up longer than anything else on this page. I was
  reading it as the algebra kind, where both sides are just claimed to be
  equal, so writing it the other way round looked like it should be fine.
- `5 = x` is what sorted it out. Five is five. You cannot make it into
  something else, so there is nothing on the left for Python to change.
  Once that made sense, `"Ada" = name` was obviously the same thing.
- How I would say it to myself: the left side has to be something you can
  point at a value. A name can be pointed somewhere. A value is already
  itself.
- `a = a + 5` looked wrong to me at first. It stops being strange once you
  know the right side is finished before the name moves, so the `a` being
  added to is the old one.
- Labels and not boxes is worth taking seriously. Two names can sit on one
  value, and `y = x` does not tie them together afterwards.

## Recap

- `name = value` sticks a name on a value. It runs right to left, and it's an
  instruction, not an equation.
- A name points at a value. It isn't a box, and `y = x` doesn't keep the two
  in step.
- Every value has a type: `int`, `float`, `str`, `bool` to start with.
  `type(value)` tells you which.
- Names are case-sensitive, use `lower_case_with_underscores`, and shouldn't
  borrow a built-in's name.
- One `=` assigns. Comparing two values is a different thing, written `==`,
  and lesson 05 covers it.

## Next

➡️ Next: **02 · Numbers & operators**, doing arithmetic without the surprises.
Not written yet. Until then, there's the [Stage 1 overview](index.md).
