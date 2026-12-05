# 08 · Lists

> **In one sentence:** A list holds many values in order under one name, and
> unlike a string it can be changed without making a new one.

## Warm-up

<!-- draws on: 03, 06 -->

Three from the lessons before this one.

**1.** What numbers does `range(1, 4)` give you?

<details markdown>
<summary>Answer</summary>

1, 2 and 3. It stops before the second number.

</details>

**2.** After `word = "ada"` and `word.upper()`, what does `print(word)` show?

<details markdown>
<summary>Answer</summary>

`ada`. A string method hands back a new string and leaves the original alone.
Hold onto that, because this lesson is about a type that does the opposite.

</details>

**3.** What does `print("Ada"[0])` show?

<details markdown>
<summary>Answer</summary>

`A`. Position 0 is the first one. Lists are numbered the same way.

</details>

## What & why

Three names for three values is fine. Thirty is not, and you can't loop over
names you had to type out one at a time anyway.

A **list** is one name holding many values, kept in the order you put them in:

```python
names = ["Ada", "Alan", "Grace"]
```

Square brackets, commas between the values. You reach into it by position,
counting from zero, exactly like a string. `len()` works the same too.

The real difference from a string is what happens when you change it. A
string can't be changed at all, so a string method leaves the original alone
and hands back a result.
A list **can** be changed, so its methods change the list itself and hand
back nothing. That single difference is behind three of the five mistakes
below, and it's worth getting straight now rather than later.

## Syntax

```python
names = ["Ada", "Alan", "Grace"]

print(names[1])  # -> Alan
```

## Worked examples

### Example 1: getting values out

Everything here you already know from strings, pointed at a list instead.

```python
names = ["Ada", "Alan", "Grace"]

print(names)  # -> ['Ada', 'Alan', 'Grace']
print(names[0])  # -> Ada
print(names[-1])  # -> Grace
print(names[0:2])  # -> ['Ada', 'Alan']
print(len(names))  # -> 3
```

Printing the whole list shows the brackets and the quotes, because that's what
a list of strings looks like written down. A slice of a list is a list, the
same way a slice of a string is a string.

### Example 2: changing it

Decide what the list looks like after each line before you run it.

```python
names = ["Ada", "Alan"]

names.append("Grace")
print(names)

names.insert(1, "Barbara")
print(names)

names[0] = "Ada Lovelace"
print(names)

names.remove("Alan")
print(names)

last = names.pop()
print(last)
print(names)
```

<details markdown>
<summary>What it prints</summary>

```text
['Ada', 'Alan', 'Grace']
['Ada', 'Barbara', 'Alan', 'Grace']
['Ada Lovelace', 'Barbara', 'Alan', 'Grace']
['Ada Lovelace', 'Barbara', 'Grace']
Grace
['Ada Lovelace', 'Barbara']
```

`append` adds to the end, `insert` puts a value at a position and shifts the
rest along, and assigning to `names[0]` replaces what was there. `remove`
takes a value and deletes the first one that matches. `pop` is the odd one
out: it removes the last value *and* hands it back, which is why `last` holds
something.

</details>

### Example 3: what loops were waiting for

[Lesson 06](06-loops.md)'s loops had only ranges and strings to walk through. This is the
thing they were really for.

```python
for name in ["Ada", "Alan", "Grace"]:
    print(name)
```

<details markdown>
<summary>What it prints</summary>

```text
Ada
Alan
Grace
```

</details>

The other direction is just as useful: start with an empty list and fill it
as you go, the way lesson 06 built up a total.

```python
squares = []

for n in range(1, 6):
    squares.append(n * n)

print(squares)  # -> [1, 4, 9, 16, 25]
print(sum(squares))  # -> 55
print(max(squares))  # -> 25
```

`sum`, `max` and `min` take a whole list and give you one answer. Lesson 06
added numbers up by hand with a loop, which is worth having done once, but
`sum` is the one to reach for.

### Example 4: a list changes itself

Here's the contrast, side by side. Both lines look like they do the same kind
of thing. They don't.

```python
word = "ada"
print(word.upper())  # -> ADA
print(word)  # -> ada

marks = [70, 42, 91]
print(sorted(marks))  # -> [42, 70, 91]
print(marks)  # -> [70, 42, 91]
print(marks.sort())  # -> None
print(marks)  # -> [42, 70, 91]
```

`word.upper()` hands back a new string and `word` is untouched. `sorted(marks)`
hands back a new list and `marks` is untouched. But `marks.sort()` hands back
**nothing at all** and sorts `marks` where it stands.

That's not an inconsistency to memorise, it's the one rule: a method that
changes a list in place has nothing to give you back, because the change is
the point.

It has a consequence that surprises everyone once. Two names can point at the
same list, and changing it through one name changes what the other sees.

```python
a = [1, 2]
b = a

b.append(3)

print(a)  # -> [1, 2, 3]
```

`b = a` didn't make a second list, it pointed a second name at the one list,
exactly as [lesson 01](01-variables.md) described. If you want a separate one, ask for a copy.

```python
a = [1, 2]
c = a.copy()

c.append(3)

print(a)  # -> [1, 2]
print(c)  # -> [1, 2, 3]
```

## Common mistakes

### Mistake 1: a position that isn't there

```{.python notest}
names = ["Ada", "Alan", "Grace"]
print(names[3])
```

```text
IndexError: list index out of range
```

Three values, so the positions are 0, 1 and 2. The last position is always
one less than the length.

> **Fix:** `names[-1]` for the last one, whatever the length.

### Mistake 2: keeping what append gave you

```python
names = ["Ada", "Alan"]
names = names.append("Grace")

print(names)  # -> None
```

No error, and the list is gone. `append` changed the list and handed back
nothing, so `names` now points at that nothing.

> **Fix:** call it and leave the name alone. `names.append("Grace")`.

### Mistake 3: sorting as if it hands something back

```python
marks = [70, 42, 91]
print(marks.sort())  # -> None
```

The same fault wearing a different hat, and this one usually turns up inside
a `print` where the `None` is startling.

> **Fix:** `sorted(marks)` to get a sorted list, or `marks.sort()` on its own
> line and then use `marks`.

### Mistake 4: adding a value with a plus

```{.python notest}
names = ["Ada", "Alan"]
print(names + "Grace")
```

```text
TypeError: can only concatenate list (not "str") to list
```

`+` joins two lists, so it wants a list on both sides. A string isn't one,
even though it also has a length and a position 0.

> **Fix:** `names.append("Grace")` for one value, or `names + ["Grace"]` if
> you really want a new list.

### Mistake 5: removing something that isn't there

```{.python notest}
names = ["Ada", "Alan"]
names.remove("Grace")
```

```text
ValueError: list.remove(x): x not in list
```

`remove` takes a value rather than a position, and it refuses quietly to
guess when the value isn't there.

> **Fix:** check first. `"Grace" in names` is `True` or `False`, which is
> exactly what [lesson 05](05-conditionals.md)'s `if` wants.

## Exercises

The two that ask for code also live in `lessons/01-beginner/08_lists/`.

**1. Predict.** What does this print?

```python
things = ["a", "b"]
things.append("c")
things.insert(0, "z")

print(things)
print(len(things))
print(things[-1])
```

<details markdown>
<summary>Answer</summary>

```text
['z', 'a', 'b', 'c']
4
c
```

`append` went on the end, `insert(0, ...)` went on the front and pushed
everything along.

</details>

**2. Fix it.** This should print a sorted list of marks. It prints something
else.

```python
marks = [70, 42, 91]
marks = marks.sort()

print(marks)  # -> None
```

<details markdown>
<summary>Answer</summary>

`sort` changes the list and hands back nothing, so the name was pointed at
nothing. Two ways out:

```python
marks = [70, 42, 91]
marks.sort()
print(marks)  # -> [42, 70, 91]
```

```python
marks = [70, 42, 91]
print(sorted(marks))  # -> [42, 70, 91]
```

</details>

**3. Put it in order.** These lines collect the even numbers up to 10 and
print how many there are. They're scrambled.

```{.python notest}
    if n % 2 == 0:
evens = []
for n in range(1, 11):
print(f"{len(evens)} even numbers: {evens}")
        evens.append(n)
```

<details markdown>
<summary>Answer</summary>

```python
evens = []

for n in range(1, 11):
    if n % 2 == 0:
        evens.append(n)

print(f"{len(evens)} even numbers: {evens}")  # -> 5 even numbers: [2, 4, 6, 8, 10]
```

Empty list first, then the loop, with the `if` inside it and the `append`
inside that. Two levels of indent, because each one belongs to the line above
it.

</details>

**4. Write it.** Build a list of the first five multiples of 3 using a loop,
then print the list and its total.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
multiples = []

for n in range(1, 6):
    multiples.append(n * 3)

print(multiples)  # -> [3, 6, 9, 12, 15]
print(sum(multiples))  # -> 45
```

`range(1, 6)` to get five numbers, each one tripled on the way in.

</details>

**5. Extend it.** Ask for three words, one at a time, collect them in a list,
then print them sorted.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
words = []

for n in range(3):
    words.append(input(f"Word {n + 1}: "))

print(sorted(words))  # -> e.g. ['apple', 'cherry', 'pear']
```

Three lines in the box under Run, one per question. The `n + 1` is only so the
questions read `Word 1`, `Word 2`, `Word 3` rather than all the same, since
the loop counts from zero.

</details>

## Recap

- A list holds values in order: `names = ["Ada", "Alan"]`, reached by
  position from zero, with `len()` for how many.
- `append` adds to the end, `insert` adds at a position, `remove` deletes by
  value, `pop` removes the last one and hands it back.
- A loop over a list is what lesson 06 was building towards, and `append`
  inside a loop is how you fill one.
- `sum`, `max` and `min` take a whole list.
- A method that changes a list hands back `None`. `sorted(marks)` gives a new
  sorted list, `marks.sort()` sorts the one you have.
- `b = a` points a second name at the same list. Use `a.copy()` for a
  separate one.

## Next

➡️ Next: [09 · Tuples](09-tuples.md), where a handful of values travel
together and can't be changed afterwards.
