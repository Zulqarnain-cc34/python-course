# 03 · Strings

> **In one sentence:** Text in Python is a string, and everything useful you
> do to one builds a new string rather than changing the one you started
> with.

## Warm-up

Three from the last two lessons.

**1.** What does `10 / 2` print?

<details markdown>
<summary>Answer</summary>

`5.0`. `/` always gives a float, even when the division comes out even.

</details>

**2.** Why won't Python let you write `"Ada" = name`?

<details markdown>
<summary>Answer</summary>

The left of `=` has to be a name, something that can be pointed at a value.
`"Ada"` is a value already, so there is nothing there to change.

</details>

**3.** What does `int("30") + 1` print?

<details markdown>
<summary>Answer</summary>

`31`. `int()` turns the text `"30"` into the number `30` first. Without it
you get a `TypeError`.

</details>

## What & why

A string is text. Letters, digits, spaces, punctuation, an emoji, an empty
string with nothing in it at all. You make one by putting quotes round it,
and either kind of quote works: `"Ada"` and `'Ada'` build exactly the same
string. Pick one and stay with it. This course uses double quotes.

The useful way to picture a string is a row of printed characters, each one
at a numbered position. You can read the character at any position, copy any
stretch of them, and measure how many there are. What you cannot do is rub
one out and write over it. To change printed text you print a fresh copy,
and that is exactly what Python does.

That matters more than it sounds. Most of what a program handles is text:
names, anything a person types, the contents of a file, every error message
you have read so far. Lesson 02 gave you the first warning, with `age = "30"`
being text that only looks like a number.

## Syntax

```python
name = "Ada"

print(len(name))  # -> 3
print(name[0])  # -> A
print(name.upper())  # -> ADA
```

## Worked examples

### Example 1: building a line of text

Two ways to join text together, and then the one you should actually use.

```python
first = "Ada"
last = "Lovelace"

print(first + " " + last)  # -> Ada Lovelace
print("-" * 20)  # -> --------------------
```

`+` sticks two strings together. `*` repeats one, which is handy for a rule
across the page. Both of them get clumsy the moment there is more than a
word or two involved, with the quotes and the spaces to keep track of.

An f-string is the readable version. Put `f` in front of the opening quote,
and anything in braces gets worked out and dropped into the text:

```python
first = "Ada"
last = "Lovelace"
pens = 3
price = 1.5

print(f"{last}, {first}")  # -> Lovelace, Ada
print(f"{pens} pens cost £{pens * price}")  # -> 3 pens cost £4.5
```

The braces take any expression, not just a name, so the arithmetic can
happen right there. You met one of these in lesson 02 as a preview. This is
the lesson it belongs to.

### Example 2: predict this one

Counting positions is where everyone trips. Decide what each line prints
before you run it.

```python
word = "Python"

print(word[0])
print(word[5])
print(word[-1])
print(len(word))
```

<details markdown>
<summary>What it prints</summary>

```text
P
n
n
6
```

Positions start at **0**, so the first character is `word[0]` and the last
one of six is `word[5]`. A negative number counts from the right instead,
which saves the arithmetic: `word[-1]` is the last character whatever the
length is.

</details>

### Example 3: taking a slice

Two numbers in the brackets give you a stretch rather than a single
character.

```python
word = "Lovelace"

print(word[0:4])  # -> Love
print(word[:4])  # -> Love
print(word[4:])  # -> lace
print(word[-4:])  # -> lace
```

A slice runs from the first number **up to but not including** the second.
That reads like an off-by-one trap and is the opposite: it means the two
halves fit together with nothing missing and nothing repeated.

```python
word = "Lovelace"

print(word[:4] + word[4:])  # -> Lovelace
```

Leave a number out and Python uses the end it is nearest: `[:4]` starts at
the beginning, `[4:]` runs to the end. A third number steps, so `[::2]`
takes every second character and `[::-1]` walks backwards.

```python
word = "Lovelace"

print(word[::2])  # -> Lvlc
print(word[::-1])  # -> ecalevoL
```

### Example 4: a string never changes

This is the idea worth slowing down for.

```python
name = "ada"
louder = name.upper()

print(louder)  # -> ADA
print(name)  # -> ada
```

`.upper()` did not shout at `name`. It built a new string and handed it
back, leaving the original exactly as it was. Every string method works this
way, and it is why `name` still prints `ada` on the last line. Watch the two
names and the two values in
[Python Tutor](https://pythontutor.com/visualize.html#code=name%20%3D%20%22ada%22%0Alouder%20%3D%20name.upper%28%29%0Aprint%28louder%29%0Aprint%28name%29%0A&py=3&cumulative=false),
which draws them side by side.

If you want to keep the new string, point a name at it:

```python
name = "ada"
name = name.upper()

print(name)  # -> ADA
```

That is lesson 01's rebinding doing the work. The old string is untouched,
and `name` now points at the new one.

Here are the methods worth knowing on day one:

```python
print("  Ada Lovelace  ".strip())  # -> Ada Lovelace
print("ada lovelace".title())  # -> Ada Lovelace
print("ADA".lower())  # -> ada
print("Ada Lovelace".replace("Ada", "A. A."))  # -> A. A. Lovelace
print("Ada Lovelace".find(" "))  # -> 3
```

`strip` clears whitespace off both ends, which is what you want on anything
a person typed. `find` gives back the position of what you asked for, and
that position is a number you can slice with.

## Common mistakes

### Mistake 1: adding a number to text

```{.python notest}
print("3" + 4)
```

```text
TypeError: can only concatenate str (not "int") to str
```

`+` means join for text and add for numbers, and it refuses to guess which
one you meant. The quieter half of this mistake does not crash at all:

```python
print("3" + "4")  # -> 34
```

Two strings joined, exactly as asked. No error, and the wrong answer.

> **Fix:** convert first. `int("3") + 4` is `7`, and `f"{3}{4}"` is `"34"`
> if joining really was the plan.

### Mistake 2: counting from one

```{.python notest}
word = "Python"
print(word[len(word)])
```

```text
IndexError: string index out of range
```

`"Python"` has six characters, so the positions are 0 to 5. Position 6 does
not exist, and `len(word)` is always one past the end.

> **Fix:** `word[len(word) - 1]`, or far better, `word[-1]`.

### Mistake 3: trying to change one character

```{.python notest}
word = "Python"
word[0] = "J"
```

```text
TypeError: 'str' object does not support item assignment
```

Reading a position works, writing to one does not. A string cannot be
changed once it exists. The word for that is *immutable*, and it applies to
numbers too.

> **Fix:** build the new string instead: `"J" + word[1:]` gives `"Jython"`.

### Mistake 4: throwing away what a method gave you

```python
name = "  ada lovelace  "
name.strip()
name.title()

print(repr(name))  # -> '  ada lovelace  '
```

No error, no warning, and nothing happened. Both methods built a new string
and nobody kept either one, so `name` still has its spaces and its lower
case. This is the most common string bug there is, and it is silent.

`repr` is printing it there instead of `print` on its own, because it shows
the quotes and the spaces. Plain `print` would hide the spaces and leave you
staring at output that looks almost right.

> **Fix:** keep the result. `name = name.strip().title()` gives
> `"Ada Lovelace"`.

### Mistake 5: an apostrophe inside single quotes

```{.python notest}
print('It's fine')
```

```text
SyntaxError: unterminated string literal (detected at line 1)
```

Python read the quote in front of `s` as the end of the string, and then
could not make sense of the rest. Any apostrophe does this: `don't`,
`Ada's`, `it's`.

> **Fix:** use the other kind of quote round it, `"It's fine"`, or put a
> backslash in front of the apostrophe, `'It\'s fine'`. The first is easier
> to read.

## Exercises

The two that ask for code also live in `lessons/01-beginner/03_strings/`.

**1. Predict.** What does this print?

```python
word = "strings"
print(len(word))
print(word[0] + word[-1])
print(word[1:4])
print(word * 2)
```

<details markdown>
<summary>Answer</summary>

```text
7
ss
tri
stringsstrings
```

`word[0]` and `word[-1]` are both `s`, joined into `ss`. The slice `[1:4]`
takes positions 1, 2 and 3, stopping before 4.

</details>

**2. Fix it.** This should print `Ada Lovelace`, tidied up and capitalised.
It prints the original instead.

```python
name = "  ada lovelace  "
name.strip()
name.title()
print(repr(name))  # -> '  ada lovelace  '
```

<details markdown>
<summary>Answer</summary>

Neither result was kept. Methods hand back a new string and change nothing:

```python
name = "  ada lovelace  "
name = name.strip().title()
print(name)  # -> Ada Lovelace
```

The two calls chain, because `strip()` gives back a string and `title()` is
happy to be called on it.

</details>

**3. Put it in order.** These lines print someone's initials and how long
their name is. They're scrambled.

```{.python notest}
print(f"{initials} · {len(full)} letters")
full = "Ada Lovelace"
initials = full[0] + full[4]
```

<details markdown>
<summary>Answer</summary>

```python
full = "Ada Lovelace"
initials = full[0] + full[4]
print(f"{initials} · {len(full)} letters")  # -> AL · 12 letters
```

The string has to exist before anything can read positions out of it, and
`initials` has to exist before the f-string can drop it in. Note that
`len(full)` is 12, counting the space.

</details>

**4. Write it.** Start from a full name in one string, like
`"Ada Lovelace"`, and print the initials with dots after them: `A.L.`. Don't
count the space by hand, work out where it is.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
full = "Ada Lovelace"
space = full.find(" ")

print(full[0] + "." + full[space + 1] + ".")  # -> A.L.
```

`find` gives the position of the space, so one past it is the first letter
of the surname. That works for any name, which hard-coding `full[4]` does
not.

</details>

**5. Extend it.** Take the backwards slice from Example 3 somewhere new:
print a word reversed, and print its middle character. Check it with
`"strings"`, which reverses to `sgnirts` and has `i` in the middle.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
word = "strings"

print(word[::-1])  # -> sgnirts
print(word[len(word) // 2])  # -> i
```

The middle is floor division from lesson 02 earning its keep: 7 characters
means `7 // 2` is 3, and position 3 is the fourth character, with three on
each side.

</details>

## My notes

<!--
Yours to write. What clicked, what didn't, what you'd tell yourself.
-->

- `name.upper()` leaving `name` alone made sense once I read a method as a
  question rather than an order. It asks what the uppercase version would be.
  If I want to keep the answer, I have to point a name at it.

## Recap

- A string is text in quotes. Either quote works, and `len()` counts the
  characters.
- Positions start at 0, so the last one is `len(s) - 1`, or just `s[-1]`.
- A slice `s[a:b]` runs up to but not including `b`, so `s[:4] + s[4:]` is
  the whole string back.
- f-strings are the readable way to build text: `f"{name} is {age}"`, and
  the braces take any expression.
- A string can never be changed. Methods like `strip`, `title` and `replace`
  hand back a new one, so the result has to be kept.

## Next

➡️ Next: [04 · Input & output](04-input-output.md), where the text comes
from the person running the program.
