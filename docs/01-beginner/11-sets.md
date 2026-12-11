# 11 · Sets

> **In one sentence:** A `set` keeps each value only once and in no
> particular order, which makes it the tool for removing duplicates and for
> asking what two collections have in common.

## Warm-up

<!-- draws on: 08, 09, 10 -->

Three from the lessons before this one.

**1.** What does `names.append("Grace")` hand back?

<details markdown>
<summary>Answer</summary>

`None`. It changes the list in place. This lesson's `add` works the same
way, and for the same reason.

</details>

**2.** A dictionary is given the same key twice. What ends up stored?

<details markdown>
<summary>Answer</summary>

The last value wins, and there is still only one key. A dictionary already
refuses duplicate keys, and a set is that idea with the values thrown away.

</details>

**3.** Why can't a tuple be changed after it is made?

<details markdown>
<summary>Answer</summary>

Because that is what a tuple is for: a group that stays put. It matters here
too, because only things that cannot change are allowed into a set.

</details>

## What & why

Here is the problem. You have a list of everyone who visited today, and the
same people came back more than once:

```python
visits = ["ada", "alan", "ada", "grace", "ada"]

print(len(visits))  # -> 5
```

Five visits, but how many people? With a list you would walk through it and
check whether you had seen each name before. A set does that for you,
because a set holds each value once and refuses the rest.

Three things to know, and the second is the one that trips people:

- **No duplicates.** Adding something that is already in there does nothing
  at all. No error, no second copy.
- **No order, and no index.** A set is not a list without repeats. There is
  no first element, and `letters[0]` is an error rather than a value.
- **`in` is what it is for.** Asking whether a value is in a set is the
  thing a set does best, and it is why you would reach for one.

## Syntax

```python
letters = {"a", "b", "a"}

print(len(letters))  # -> 2
```

<details markdown>
<summary>What it prints</summary>

```text
2
```

Curly brackets with values in them, and the repeat simply does not arrive.

</details>

## Worked examples

### Example 1: counting the people, not the visits

```python
visits = ["ada", "alan", "ada", "grace", "ada"]
people = set(visits)

print(len(visits))  # -> 5
print(len(people))  # -> 3
print(sorted(people))  # -> ['ada', 'alan', 'grace']
```

`set()` takes any collection and hands back its values with the repeats
gone. The `sorted()` is not decoration: a set has no order of its own, so
sorting is how you look at one and get the same answer twice.

### Example 2: predict this one

Decide what all three lines print before you run it.

```python
letters = {"a", "b", "a", "c"}

print(len(letters))
print("a" in letters)
print("z" in letters)
```

<details markdown>
<summary>What it prints</summary>

```text
3
True
False
```

Four values went in and three are there, because the second `a` was not a
second anything. The two `in` questions are what a set is built to answer.

</details>

### Example 3: adding and removing

```python
seen = set()
seen.add("ada")
seen.add("ada")

print(len(seen))  # -> 1

seen.discard("alan")
print(len(seen))  # -> 1
```

`add` twice is the same as `add` once. `discard` takes something out and
says nothing when it was never there, which is usually what you want.

### Example 4: what two sets share

This is the part a list cannot do neatly.

```python
monday = {"ada", "alan", "grace"}
tuesday = {"grace", "linus"}

print(sorted(monday | tuesday))  # -> ['ada', 'alan', 'grace', 'linus']
print(sorted(monday & tuesday))  # -> ['grace']
print(sorted(monday - tuesday))  # -> ['ada', 'alan']
```

`|` is everyone from either day, `&` is the people who came to both, and `-`
is the ones who came on Monday and not Tuesday. Written out with lists and
loops, each of those is several lines.

### Example 5: the unique words in a sentence

```python
def unique_words(sentence):
    return set(sentence.split())


words = unique_words("the cat the dog the bird")

print(len(words))  # -> 4
print(sorted(words))  # -> ['bird', 'cat', 'dog', 'the']
```

Lesson 07's function, lesson 03's `split()`, and a set doing the part that
would otherwise need a loop and a condition.

## Common mistakes

### Mistake 1: empty curly brackets are a dictionary

```python
empty = {}
print(type(empty))  # -> <class 'dict'>

really_empty = set()
print(type(really_empty))  # -> <class 'set'>
```

Curly brackets were a dictionary before they were a set, and the empty pair
still belongs to dictionaries. There is no literal for an empty set, so
`set()` is the only way to write one.

> **Fix:** `set()` for an empty one. `{1, 2}` is fine once it has values in
> it.

### Mistake 2: asking for the first one

```{.python notest}
letters = {"a", "b", "c"}
print(letters[0])
```

```text
TypeError: 'set' object is not subscriptable
```

*Subscriptable* means "you can put brackets after it". A list and a string
both are, because position means something in them. In a set it does not, so
there is no position 0 to hand back.

> **Fix:** if you need an order, use a list, or `sorted(letters)` to get one.

### Mistake 3: expecting the printed order

```{.python notest}
letters = {"c", "a", "b"}
print(letters)
```

This one has no error and no promised answer, which is why there is no
output printed above it. Python will show you the three letters in *some*
order, and it is allowed to pick a different one the next time the program
runs. Nothing is wrong when that happens.

> **Fix:** `print(sorted(letters))` when you want to look at a set, and never
> write code that depends on which one comes out first.

### Mistake 4: putting a list in a set

```{.python notest}
seen = set()
seen.add(["ada", "alan"])
```

```text
TypeError: unhashable type: 'list'
TypeError: cannot use 'list' as a set element (unhashable type: 'list')
```

Python prints one of those two, not both: the first on 3.12 and 3.13, the
second on 3.14. *Unhashable* means the value can change, and a set has to be
able to recognise what it is already holding. A list can change, so it is
not allowed in. A tuple cannot, so it is.

> **Fix:** `seen.add(("ada", "alan"))`, with the round brackets of lesson 09.

### Mistake 5: removing something that is not there

```{.python notest}
letters = {"a", "b"}
letters.remove("z")
```

```text
KeyError: 'z'
```

`remove` insists the value was there. `discard` does the same job and stays
quiet when it was not.

> **Fix:** `letters.discard("z")` unless you actually want to hear about it.

## Exercises

The two that ask for code also live in `lessons/01-beginner/11_sets/`.

**1. Predict.** What does this print?

```python
numbers = {1, 2, 2, 3}
numbers.add(3)

print(len(numbers))
print(4 in numbers)
```

<details markdown>
<summary>Answer</summary>

```text
3
False
```

The repeated `2` never made it in, and adding a `3` that was already there
changed nothing. There is no `4`, so the second line is `False`.

</details>

**2. Fix it.** This should collect the letters of a word. It collects
nothing.

```{.python notest}
letters = {}
for letter in "banana":
    letters.add(letter)
```

```text
AttributeError: 'dict' object has no attribute 'add'
```

<details markdown>
<summary>Answer</summary>

`{}` made a dictionary, and dictionaries have no `add`. An empty set needs
`set()`.

```python
letters = set()

for letter in "banana":
    letters.add(letter)

print(len(letters))  # -> 3
```

</details>

**3. Put it in order.** These lines print the letters shared by two words.
They're scrambled.

```{.python notest}
print(sorted(first & second))
second = set("salad")
first = set("bread")
```

<details markdown>
<summary>Answer</summary>

```python
first = set("bread")
second = set("salad")

print(sorted(first & second))  # -> ['a', 'd']
```

Both sets first, then the question about them. `set()` on a string gives you
its letters, repeats removed, which is why `salad` contributes one `a`.

</details>

**4. Write it.** Ask for a sentence and print how many different words it
has.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
sentence = input("A sentence: ")
words = set(sentence.split())

print(f"{len(words)} different words")  # -> e.g. 1 different words
```

</details>

**5. Extend it.** Print the letters that appear in both `"python"` and
`"typing"`, in alphabetical order.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
first = set("python")
second = set("typing")

print(sorted(first & second))  # -> ['n', 'p', 't', 'y']
```

`sorted()` is doing real work here: without it the three letters would come
out in an order you cannot predict.

</details>

## Recap

- A set holds each value once. Adding a duplicate does nothing.
- It has no order and no index, so `letters[0]` is an error. Sort it when you
  want to look at it.
- `{}` is an empty dictionary. An empty set is `set()`.
- `add` puts one in, `discard` takes one out quietly, `remove` complains if
  it was not there.
- `|` combines two sets, `&` is what they share, `-` is what the first has
  and the second does not.
- Only values that cannot change are allowed in, so a tuple can go in and a
  list cannot.

## Next

➡️ Next: **12 · Scope**, where it starts to matter which parts of a program
can see which names. Not written yet, and it opens Stage 2. The one lesson
of Stage 2 that is written is
[13 · Modules & packages](../02-intermediate/13-modules.md), which reads
fine without 12. There's also the [Stage 1 overview](index.md).
