# 10 · Dictionaries

> **In one sentence:** A dictionary looks a value up by a name you chose,
> instead of by a position you have to remember.

## Warm-up

<!-- draws on: 08, 09 -->

Three from the lessons before this one.

**1.** What makes a tuple a tuple?

<details markdown>
<summary>Answer</summary>

The comma, not the brackets. `(5)` is a number; `(5,)` is a tuple of one.

</details>

**2.** Given `people = [("Ada", 36)]`, what does `for name, age in people:` do
each time round?

<details markdown>
<summary>Answer</summary>

It takes one tuple out of the list and unpacks it into the two names, so
`name` is `"Ada"` and `age` is `36`.

</details>

**3.** Does `names.append("Grace")` hand back a new list?

<details markdown>
<summary>Answer</summary>

No. It changes the list where it stands and hands back `None`.

</details>

## What & why

[Lesson 09](09-tuples.md) finished with a list of pairs, which works and reads well:

```python
people = [("Ada", 90), ("Alan", 72)]

for name, score in people:
    print(f"{name} scored {score}")
```

Now answer one question about it: **what did Ada score?** You have to walk the
whole list, checking the first value of every tuple until one matches. With two
people that's silly. With two thousand it's slow, and the code that does it
buries the thing you actually wanted.

A **dictionary** holds the same pairs, arranged so you can just ask. The part
before each colon is the **key**, the part after is the **value**:

```python
scores = {"Ada": 90, "Alan": 72}

print(scores["Ada"])  # -> 90
```

No loop. Square brackets again, as with a list, but what goes inside is a key
you chose rather than a position Python handed out.

Three things follow from that, and the third is where lesson 09 pays off:

- **Keys are unique.** Assign to the same key twice and the second one wins.
- **A dictionary keeps the order things were added**, so looping over it is
  predictable rather than a lottery.
- **A key has to be something that can't change** — a string, a number, a
  tuple. Not a list.

## Syntax

```python
scores = {"Ada": 90}

print(scores["Ada"])  # -> 90
print(len(scores))  # -> 1
```

## Worked examples

### Example 1: reading, adding and changing

```python
scores = {"Ada": 90, "Alan": 72}

print(scores["Ada"])  # -> 90
print(len(scores))  # -> 2

scores["Grace"] = 88
print(scores)  # -> {'Ada': 90, 'Alan': 72, 'Grace': 88}

scores["Ada"] = 95
print(scores["Ada"])  # -> 95
print(len(scores))  # -> 3
```

Look carefully at those last two assignments: **the same line both adds a new
key and changes an existing one.** Which it does depends only on whether the
key was already there, and Python never asks which you meant. That is handy
right up until the moment you misspell a key, which is mistake 4 below.

### Example 2: predict what `in` looks at

Decide all three before you run it.

```python
scores = {"Ada": 90, "Alan": 72}

print("Ada" in scores)
print(90 in scores)
print(90 in scores.values())
```

<details markdown>
<summary>What it prints</summary>

```text
True
False
True
```

`in` on a dictionary asks about **keys**. `90` is a value, so the second line
is `False` even though 90 is plainly in there. When you really mean the values,
say so: `in scores.values()`.

This is the single most common misreading of a dictionary, and note that it
fails quietly — a wrong `False`, not an error.

</details>

### Example 3: looping over one

Loop over a dictionary and you get its keys:

```python
scores = {"Ada": 90, "Alan": 72}

for name in scores:
    print(name)
```

<details markdown>
<summary>What it prints</summary>

```text
Ada
Alan
```

Keys, not values, and in the order they were added.

</details>

Most of the time you want both halves, and `.items()` hands you each pair as a
tuple — so lesson 09's unpacking does the work:

```python
scores = {"Ada": 90, "Alan": 72}

for name, score in scores.items():
    print(f"{name} scored {score}")
```

<details markdown>
<summary>What it prints</summary>

```text
Ada scored 90
Alan scored 72
```

That is exactly the loop from the start of this lesson, over a dictionary
instead of a list of tuples, and now `scores["Ada"]` works too.

</details>

`.keys()` and `.values()` give you one half at a time:

```python
scores = {"Ada": 90, "Alan": 72}

print(list(scores.keys()))  # -> ['Ada', 'Alan']
print(list(scores.values()))  # -> [90, 72]
print(sum(scores.values()))  # -> 162
```

### Example 4: `.get()`, and the pattern you'll use most

Asking for a key that isn't there is an error. `.get()` asks without the risk:

```python
scores = {"Ada": 90}

print(scores.get("Ada"))  # -> 90
print(scores.get("Grace"))  # -> None
print(scores.get("Grace", 0))  # -> 0
```

With one argument you get `None` for a missing key; with two, you get whatever
you passed as the second. That second form makes counting things short:

```python
votes = ["yes", "no", "yes", "yes"]
tally = {}

for vote in votes:
    tally[vote] = tally.get(vote, 0) + 1

print(tally)  # -> {'yes': 3, 'no': 1}
```

Read the middle line as *the count for this vote is whatever it was, or zero if
this is the first one, plus one*. It is the accumulator from [lesson 06](06-loops.md) with a
separate running total per key, and it is worth knowing by heart.

## Common mistakes

### Mistake 1: a key that isn't there

```{.python notest}
scores = {"Ada": 90, "Alan": 72}
print(scores["Grace"])
```

```text
KeyError: 'Grace'
```

A `KeyError` quotes the key you asked for, which is usually enough to spot a
typo or a name that was never added.

> **Fix:** `scores.get("Grace", 0)` for a default, or check first with
> `if "Grace" in scores:`.

### Mistake 2: expecting `in` to find a value

```python
scores = {"Ada": 90}

print(90 in scores)  # -> False
```

No error, and the answer is wrong by any reading of the code. `in` looks at
keys only.

> **Fix:** `90 in scores.values()`.

### Mistake 3: a list as a key

```{.python notest}
seats = {}
seats[["Ada", "Alan"]] = "front row"
```

```text
TypeError: unhashable type: 'list'
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
```

Python prints one of those two, not both: the first on 3.12 and 3.13, the
second on 3.14. Error wording does change between versions, and this is a case
where the two share nothing but the name.

*Unhashable* means "can't be used as a key", and a list can't because a list
can change. A key has to stay the same as long as it's in the dictionary,
otherwise the value filed under it could never be found again.

> **Fix:** a tuple, which is exactly the fixed group lesson 09 built:
> `seats[("Ada", "Alan")] = "front row"`. That is the practical reason tuples
> exist alongside lists.

### Mistake 4: a typo that doesn't fail

```python
scores = {"Ada": 90}
scores["Adaa"] = 95

print(scores)  # -> {'Ada': 90, 'Adaa': 95}
```

The nastier half of Example 1. Misspell a key when **reading** and you get a
`KeyError` immediately. Misspell it when **writing** and Python adds the key
you typed, says nothing, and leaves the real one untouched. The bug surfaces
later, somewhere else, as a value that never updated.

> **Fix:** nothing to fix here but your attention. When a value mysteriously
> won't change, print the whole dictionary and count the keys.

### Mistake 5: reaching for a position

```{.python notest}
scores = {"Ada": 90, "Alan": 72}
print(scores[0])
```

```text
KeyError: 0
```

[Lesson 08](08-lists.md) made `[0]` mean *the first one*. Here the brackets hold a key, so `0`
is read as a key you never added — and the error says `KeyError`, not
`IndexError`, which is the clue.

> **Fix:** use the key, `scores["Ada"]`. If you genuinely want the first pair
> in order, loop with `.items()` and stop after one.

## Exercises

The two that ask for code also live in `lessons/01-beginner/10_dictionaries/`.

**1. Predict.** What does this print?

```python
stock = {"apples": 4, "pears": 2}
stock["apples"] = stock["apples"] + 10
stock["plums"] = 1

print(stock["apples"])
print(len(stock))
print("pears" in stock)
print(2 in stock)
```

<details markdown>
<summary>Answer</summary>

```text
14
3
True
False
```

The third line adds a key, so the length is 3. The last line is `False`
because `2` is a value, not a key.

</details>

**2. Fix it.** This should print how many pears there are, and prints an error
instead.

```{.python notest}
stock = {"apples": 4, "pears": 2}
print(stock["Pears"])
```

```text
KeyError: 'Pears'
```

<details markdown>
<summary>Answer</summary>

Keys are case-sensitive, exactly like names in [lesson 01](01-variables.md). The key is `"pears"`.

```python
stock = {"apples": 4, "pears": 2}

print(stock["pears"])  # -> 2
```

</details>

**3. Put it in order.** These lines print each capital city and the country it
belongs to. They're scrambled.

```{.python notest}
for country, city in capitals.items():
capitals = {"France": "Paris", "Japan": "Tokyo"}
    print(f"The capital of {country} is {city}")
```

<details markdown>
<summary>Answer</summary>

```python
capitals = {"France": "Paris", "Japan": "Tokyo"}

for country, city in capitals.items():
    print(f"The capital of {country} is {city}")
```

<details markdown>
<summary>What it prints</summary>

```text
The capital of France is Paris
The capital of Japan is Tokyo
```

</details>

The dictionary has to exist before the loop can walk it, and `.items()` gives
each pair for the two names to unpack.

</details>

**4. Write it.** Make a dictionary of three people's ages. Add a fourth person,
then loop over it printing one line per person, and finish by printing the
total of all the ages.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
ages = {"Ada": 36, "Alan": 41, "Grace": 45}
ages["Edsger"] = 42

for who, age in ages.items():
    print(f"{who} is {age}")

print(f"Total: {sum(ages.values())}")
```

<details markdown>
<summary>What it prints</summary>

```text
Ada is 36
Alan is 41
Grace is 45
Edsger is 42
Total: 164
```

</details>

`sum()` works on `.values()` because they're numbers, the same way it worked
on a list in lesson 08.

</details>

**5. Extend it.** Count how many times each letter appears in a word, using the
`.get()` pattern from Example 4. Print the dictionary. Check it with
`"bookkeeper"`, where `e` appears three times.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
word = "bookkeeper"
counts = {}

for letter in word:
    counts[letter] = counts.get(letter, 0) + 1

print(counts)  # -> {'b': 1, 'o': 2, 'k': 2, 'e': 3, 'p': 1, 'r': 1}
```

Lesson 06 looped over the letters of a string; this keeps a separate total for
each one. Swap the word for a sentence and it counts spaces too, which is a
good sign it's really looking at every character.

</details>

## Recap

- A dictionary stores key and value pairs: `scores = {"Ada": 90}`, read back
  with `scores["Ada"]`.
- The same `scores[key] = value` both adds a key and changes one, so a typo on
  the left adds a key instead of failing.
- Keys are unique, kept in the order added, and have to be unchangeable — a
  string, a number or a tuple, never a list.
- `in` checks **keys**. For values, say `in scores.values()`.
- Looping gives keys; `.items()` gives both halves for unpacking.
- `.get(key)` hands back `None` instead of raising, and `.get(key, 0)` hands
  back your default — which makes `counts[x] = counts.get(x, 0) + 1` the way to
  count things.

## Next

➡️ Next: **11 · Sets**, where a collection keeps only what's unique and can be
compared against another. Not written yet. Until then, there's the
[Stage 1 overview](index.md).
