# 06 · Loops

> **In one sentence:** `for` walks through something you already have and
> `while` repeats until a condition stops holding, so work you'd copy out
> twenty times gets written once.

## Warm-up

<!-- draws on: 03, 04, 05 -->

Three from the lessons before this one.

**1.** What does `print("Ada"[1])` show?

<details markdown>
<summary>Answer</summary>

`d`. Counting starts at zero, so position 1 is the second character. This
lesson walks through a string one character at a time, so it's worth having
that straight.

</details>

**2.** An `if` line ends with a colon. What does Python require on the next
line?

<details markdown>
<summary>Answer</summary>

An indented block. The colon promises one and the indent delivers it. A `for`
line works exactly the same way.

</details>

**3.** Someone types `7`. What does `input()` hand back?

<details markdown>
<summary>Answer</summary>

The text `"7"`. Still text, even inside a loop, so it still needs converting
before you do arithmetic with it.

</details>

## What & why

Here's the problem a loop solves. Print the numbers 1 to 5 with what you know
so far, and it's five almost-identical lines. Print 1 to 500 and the approach
falls apart.

A loop is the fix, and there are two shapes of it:

- **`for`** when you know what you're going through: every character of a
  string, every number in a range. It ends on its own, once it reaches the
  end.
- **`while`** when you don't know how many times, only the condition that
  keeps it going. It ends when that condition stops being true, which means
  something inside the loop has to change it.

`range(5)` is the usual thing to go through. It counts from 0 and stops
*before* the number you give it, so `range(5)` is 0, 1, 2, 3, 4. Five
numbers, and 5 isn't one of them. That exclusive end catches everyone once.

The punctuation is the same as [lesson 05](05-conditionals.md): a colon ends the `for` line, and the
body is indented underneath. The loop variable is an ordinary name, pointed at
a new value each time round, exactly like any other assignment.

## Syntax

```python
for number in range(3):
    print(number)
```

<details markdown>
<summary>What it prints</summary>

```text
0
1
2
```

</details>

## Worked examples

### Example 1: three ways to count

Decide what each loop prints before you run it. The `end=" "` from [lesson 04](04-input-output.md)
keeps each loop on one line.

```python
for n in range(4):
    print(n, end=" ")
print()

for n in range(2, 6):
    print(n, end=" ")
print()

for n in range(0, 10, 3):
    print(n, end=" ")
print()
```

<details markdown>
<summary>What it prints</summary>

```text
0 1 2 3 
2 3 4 5 
0 3 6 9 
```

One number means where to stop. Two means start and stop. Three means start,
stop and how big a step to take. Every one of them stops before the second
number, which is why the first line ends at 3 and not 4.

</details>

### Example 2: one character at a time

A string is already something a `for` loop can walk through, no range needed.

```python
for letter in "Ada":
    print(letter)
```

<details markdown>
<summary>What it prints</summary>

```text
A
d
a
```

</details>

### Example 3: building up an answer

This is the pattern you'll use most. Start with a name holding nothing much,
then add to it each time round.

```python
total = 0

for number in range(1, 6):
    total = total + number

print(total)  # -> 15
```

`total = total + number` is [lesson 01](01-variables.md)'s trick doing real work: the right side
is worked out with the current value, and the answer becomes the new one. Five
times through, and `total` has climbed 0, 1, 3, 6, 10, 15. Note that `print`
is outside the loop, so it runs once at the end rather than five times.

### Example 4: a loop that stops when you say

A `while` loop repeats as long as its condition holds.

```python
count = 3

while count > 0:
    print(f"{count}...")
    count = count - 1

print("Go")
```

<details markdown>
<summary>What it prints</summary>

```text
3...
2...
1...
Go
```

`count = count - 1` is the important line. Without it the condition would
never change and the loop would never end.

</details>

Sometimes the natural condition is "keep going until something happens", and
`break` gets you out the moment it does.

```python
number = 0

while True:
    number = number + 1
    if number * number > 50:
        break

print(number)  # -> 8
```

`while True` would run forever on its own. The `break` is what ends it, as
soon as a square passes 50.

## Common mistakes

### Mistake 1: expecting the last number

```python
for n in range(1, 10):
    print(n, end=" ")
```

<details markdown>
<summary>What it prints</summary>

```text
1 2 3 4 5 6 7 8 9 
```

Nine numbers, not ten. `range(1, 10)` stops before 10.

</details>

> **Fix:** to include 10, ask for `range(1, 11)`.

### Mistake 2: a while loop that never ends

Don't run this one. Nothing changes `count`, so the condition stays true
forever and the program never gets past it.

```text
count = 3

while count > 0:
    print(count)
```

In a terminal, `Ctrl+C` stops it. In a browser tab it's the tab that has to
go, which is why there's no Run button on it here.

> **Fix:** change the thing the condition tests, inside the loop.
> `count = count - 1`.

### Mistake 3: nothing indented underneath

```{.python notest}
for letter in "Ada":
print(letter)
```

```text
IndentationError: expected an indented block after 'for' statement on line 1
```

The same error lesson 05's `if` gives, for the same reason. See
[IndentationError](../errors/indentationerror.md).

> **Fix:** indent the body.

### Mistake 4: looping over a number

```{.python notest}
for number in 5:
    print(number)
```

```text
TypeError: 'int' object is not iterable
```

`5` is a single value, not a collection of things to walk through. "Iterable"
is the word for something a `for` loop can go through, and a string is one
while a number isn't.

> **Fix:** `for number in range(5):`.

### Mistake 5: the body that escaped

```python
for letter in "Ada":
    pass

print(letter)  # -> a
```

No error, just one line of output instead of three. The `print` isn't indented
under the `for`, so it isn't part of the loop. It runs once after the loop has
finished, which leaves the loop variable holding whatever it had last.

> **Fix:** indent anything that should happen each time round. Indentation
> isn't style here, it's the meaning.

## Exercises

The two that ask for code also live in `lessons/01-beginner/06_loops/`.

**1. Predict.** What does this print?

```python
for n in range(3):
    print(n * 2)

print("done")
```

<details markdown>
<summary>Answer</summary>

```text
0
2
4
done
```

`range(3)` gives 0, 1 and 2, so the doubles are 0, 2 and 4. `done` isn't
indented, so it prints once at the end.

</details>

**2. Fix it.** This should print each character of a word. It fails.

```{.python notest}
word = "cat"
for letter in word
    print(letter)
```

```text
SyntaxError: expected ':'
```

<details markdown>
<summary>Answer</summary>

The `for` line needs a colon, the same as an `if`.

```python
word = "cat"

for letter in word:
    print(letter)
```

</details>

**3. Put it in order.** These lines count how many characters a typed word has
by adding one at a time. They're scrambled.

```{.python notest}
    count = count + 1
count = 0
print(f"{word} has {count} characters")
word = input("A word: ")
for letter in word:
```

<details markdown>
<summary>Answer</summary>

```python
word = input("A word: ")
count = 0

for letter in word:
    count = count + 1

print(f"{word} has {count} characters")  # -> e.g. 42 has 2 characters
```

Ask, set the total to zero, add one per character, print at the end. `len()`
from [lesson 03](03-strings.md) would do this in one line, which is rather the point of knowing
both.

</details>

**4. Write it.** Ask for a word and print each of its characters on its own
line.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
word = input("A word: ")

for letter in word:
    print(letter)
```

</details>

**5. Extend it.** Ask for a number and print the total of every number from 1
up to and including it. For 5 that's 15.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
limit = int(input("Up to which number? "))
total = 0

for number in range(1, limit + 1):
    total = total + number

print(f"Total: {total}")  # -> e.g. Total: 903
```

The `+ 1` is there because `range` stops before its second number, and the
question asked for a total that includes the number itself.

</details>

## Recap

- A `for` loop goes through something known: a range of numbers, or the
  characters of a string.
- `range(5)` is 0 to 4. One argument is the stop, two are start and stop,
  three add a step.
- A `while` loop repeats while its condition holds, so something inside has to
  change that condition or it never ends.
- `break` leaves a loop immediately, which is what makes `while True` usable.
- Start a total at zero before the loop and add to it inside, then print it
  after.
- What's indented under the loop runs every time round. What isn't, runs once.

## Next

➡️ Next: [07 · Functions](07-functions.md), where a piece of work gets a name
you can call again, so the total you just built can be reused instead of
copied out.
