# 09 · Tuples

> **In one sentence:** A tuple is a handful of values that belong together
> and can't be changed afterwards, which is exactly what you want for things
> that were never going to change.

## Warm-up

<!-- draws on: 03, 08 -->

Three from the lessons before this one.

**1.** What does `marks.sort()` hand back?

<details markdown>
<summary>Answer</summary>

`None`. It sorts the list where it stands, so there's nothing to hand back.
`sorted(marks)` is the one that gives you a list.

</details>

**2.** After `a = [1, 2]` and `b = a`, you run `b.append(3)`. What's in `a`?

<details markdown>
<summary>Answer</summary>

`[1, 2, 3]`. `b = a` pointed a second name at the same list.

</details>

**3.** What does `print("Lovelace"[0:4])` show?

<details markdown>
<summary>Answer</summary>

`Love`. A slice runs up to but not including the second number.

</details>

## What & why

A list is for values that come and go: things you'll add to, remove from,
sort. Plenty of groups aren't like that. A point on a grid is an `x` and a
`y`. A colour is three numbers. A date is a year, a month and a day. Nobody
is going to `append` a fourth thing to a date.

A **tuple** is that shape. Round brackets instead of square ones:

```python
point = (3, 4)
```

Everything you learned about reading a list works unchanged: position from
zero, negative positions, slices, `len()`. What's gone is every way of
changing it. No `append`, no `remove`, no assigning to a position.

That sounds like a list with features removed, and it's worth saying why
you'd choose one on purpose:

- It says **this is not going to change**, to anyone reading the code and to
  Python, which will stop you if you try.
- It's the natural shape for a fixed group of **different** things. A list
  usually holds many of the same kind of thing; a tuple usually holds one of
  each.
- It unpacks neatly into separate names, which is the part you'll use most
  and the reason [lesson 01](01-variables.md) left `a, b = b, a` for this lesson.

## Syntax

```python
point = (3, 4)

print(point[0])  # -> 3
print(len(point))  # -> 2
```

## Worked examples

### Example 1: reading one is nothing new

```python
point = (3, 4)

print(point)  # -> (3, 4)
print(point[0])  # -> 3
print(point[-1])  # -> 4
print(len(point))  # -> 2
print(point[0:1])  # -> (3,)
```

Only the last line is a surprise, and it's the subject of the next example: a
slice of a tuple is a tuple, and a one-value tuple prints with a trailing
comma.

### Example 2: the comma is what makes it

Predict this one before you run it. It catches everybody once.

<!-- Brace fence on purpose: ruff would delete the brackets this example is about. -->
```{.python}
one = (5)
pair = (5,)

print(type(one))
print(type(pair))
print(len(pair))
```

<details markdown>
<summary>What it prints</summary>

```text
<class 'int'>
<class 'tuple'>
1
```

`(5)` is not a tuple. The brackets are the ordinary brackets you'd use in
arithmetic, so `(5)` is just `5`. What makes a tuple is the **comma**, which
is why a tuple of one value needs that lonely trailing comma to exist at all.

</details>

The brackets are often optional for the same reason:

```python
bare = 3, 4

print(bare)  # -> (3, 4)
print(())  # -> ()
```

Write the brackets anyway. They cost nothing and they show the reader what
the comma is doing.

### Example 3: unpacking, and the promise from lesson 01

A tuple can be taken apart into separate names in one line, as long as the
number of names matches.

```python
point = (3, 4)
x, y = point

print(x)  # -> 3
print(y)  # -> 4
```

That's what makes the swap work, the one lesson 01 said would make sense
here:

```python
a = "first"
b = "second"

a, b = b, a

print(a, b)  # -> second first
```

The right side is worked out first, exactly as lesson 01 described: Python
builds the tuple `("second", "first")`, and only then hands the two values
out to the names on the left. The old values are safely inside the tuple
before either name moves, so nothing is lost and no third name is needed.

Unpacking really earns its keep in a loop, over a list of tuples:

```python
people = [("Ada", 36), ("Alan", 41)]

for name, age in people:
    print(f"{name} is {age}")
```

<details markdown>
<summary>What it prints</summary>

```text
Ada is 36
Alan is 41
```

Each time round, the loop takes one tuple from the list and unpacks it into
`name` and `age`. Compare it with `person[0]` and `person[1]` scattered
through the body and it's clear why this is the usual way to write it.

</details>

### Example 4: which one should you reach for

Everything that only *reads* works on both.

```python
as_list = [3, 1, 2]
as_tuple = (3, 1, 2)

print(len(as_tuple))  # -> 3
print(max(as_tuple))  # -> 3
print(sum(as_tuple))  # -> 6
print(sorted(as_tuple))  # -> [1, 2, 3]
```

Note what `sorted` hands back: a **list**, even though it was given a tuple.
`sorted` always builds a list, and the tuple it was given is untouched, which
it would have to be.

The rule of thumb: reach for a list by default, and a tuple when the group is
fixed and the positions mean something. `(3, 4)` as a point is a tuple
because position 0 is the `x` and position 1 is the `y`, and swapping them
would be a bug rather than a sort.

## Common mistakes

### Mistake 1: trying to change one

```{.python notest}
point = (3, 4)
point[0] = 5
```

```text
TypeError: 'tuple' object does not support item assignment
```

This is the whole point of a tuple rather than a fault in it. If this line is
one you need, you wanted a list.

> **Fix:** use a list, or build a new tuple: `point = (5, point[1])`.

### Mistake 2: looking for append

```{.python notest}
point = (3, 4)
point.append(5)
```

```text
AttributeError: 'tuple' object has no attribute 'append'
```

A tuple has no methods that change it, because there is no version of it that
has changed.

> **Fix:** `point + (5,)` builds a new, longer tuple. Note the comma.

### Mistake 3: brackets without a comma

<!-- Brace fence on purpose: ruff would delete the brackets this example is about. -->
```{.python}
single = (5)

print(type(single))  # -> <class 'int'>
```

No error, which is what makes it worth knowing. You meant a tuple of one and
you got a number, and the trouble shows up somewhere else entirely, usually
in a loop that walks through digits you didn't expect.

> **Fix:** `single = (5,)`.

### Mistake 4: the wrong number of names

Unpacking is strict in both directions. Three names for two values:

```{.python notest}
point = (3, 4)
x, y, z = point
```

```text
ValueError: not enough values to unpack (expected 3, got 2)
```

And two names for three values:

```{.python notest}
point = (3, 4, 5)
x, y = point
```

```text
ValueError: too many values to unpack
```

That second message is quoted short on purpose, because Python finishes it
differently depending on its version: 3.12 and 3.13 end with `(expected 2)`,
and 3.14 ends with `(expected 2, got 3)`. Error wording does change between
versions, which is worth meeting once here rather than the day an error you
look up online doesn't quite match your screen.

> **Fix:** match the number of names to the length, or take one value at a
> time with `point[0]`.

### Mistake 5: a tuple can hold something that changes

```python
row = ([1, 2], "fixed")
row[0].append(3)

print(row)  # -> ([1, 2, 3], 'fixed')
```

No error, and the thing that couldn't be changed looks different. Nothing has
gone wrong with the tuple: it still points at the same two values it always
did. One of those values happens to be a list, and the list changed.

> **Fix:** nothing to fix, but know what the promise covers. A tuple fixes
> *which* values are in it, not what those values are like inside.

## Exercises

The two that ask for code also live in `lessons/01-beginner/09_tuples/`.

**1. Predict.** What does this print?

```python
things = (1, 2, 3)
a, b, c = things

print(a + c)
print(things[1:])
print(len(things[1:]))
```

<details markdown>
<summary>Answer</summary>

```text
4
(2, 3)
2
```

`a` is 1 and `c` is 3. Slicing a tuple gives a tuple, and `[1:]` drops the
first value.

</details>

**2. Fix it.** This should print the two halves of a name separately. It
fails.

```{.python notest}
full = ("Ada", "Lovelace")
first, last, title = full
print(first, last)
```

```text
ValueError: not enough values to unpack (expected 3, got 2)
```

<details markdown>
<summary>Answer</summary>

Three names, two values. There is no title in the tuple.

```python
full = ("Ada", "Lovelace")
first, last = full

print(first, last)  # -> Ada Lovelace
```

</details>

**3. Put it in order.** These lines print each colour and its hex code from a
list of pairs. They're scrambled.

```{.python notest}
for name, code in colours:
colours = [("red", "#f00"), ("blue", "#00f")]
    print(f"{name} is {code}")
```

<details markdown>
<summary>Answer</summary>

```python
colours = [("red", "#f00"), ("blue", "#00f")]

for name, code in colours:
    print(f"{name} is {code}")
```

<details markdown>
<summary>What it prints</summary>

```text
red is #f00
blue is #00f
```

</details>

The list comes first, then the loop that unpacks each pair into two names.

</details>

**4. Write it.** Make a tuple holding a person's name and two test scores.
Unpack it into three names, then print a sentence with the name and the total
of the two scores.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
scores = ("Ada", 90, 72)
name, first, second = scores

print(f"{name} scored {first + second} in total")  # -> Ada scored 162 in total
```

</details>

**5. Extend it.** Start from a list of two or three `(name, score)` pairs.
Loop over it, unpacking each pair, and print one line per person. Keep a
running total as you go and print it at the end.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
people = [("Ada", 90), ("Alan", 72), ("Grace", 88)]
total = 0

for name, score in people:
    print(f"{name}: {score}")
    total = total + score

print(f"Total: {total}")
```

<details markdown>
<summary>What it prints</summary>

```text
Ada: 90
Alan: 72
Grace: 88
Total: 250
```

</details>

The accumulator from [lesson 06](06-loops.md), with [lesson 08](08-lists.md)'s list holding this lesson's
tuples.

</details>

## Recap

- A tuple is a fixed group of values: `point = (3, 4)`. Reading one works
  exactly like a list.
- The **comma** makes a tuple, not the brackets. `(5)` is a number, `(5,)` is
  a tuple of one.
- Nothing can change it: no `append`, no assigning to a position. That's the
  reason to choose one.
- `x, y = point` unpacks it, which is what makes `a, b = b, a` work, and
  `for name, age in people:` unpacks as it loops.
- `sorted()` on a tuple hands back a list.
- A tuple fixes which values it holds. If one of them is a list, that list can
  still change.

## Next

➡️ Next: [10 · Dictionaries](10-dictionaries.md), where a value is looked up by
name instead of by position.
