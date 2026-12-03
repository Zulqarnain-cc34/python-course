# 04 · Input & output

> **In one sentence:** Asking a question gets you back whatever the person
> typed, always as text, and printing a clear answer is worth as much care as
> working the answer out.

## Warm-up

Three from the lessons before this one.

**1.** What does `print("3" + "4")` show?

<details markdown>
<summary>Answer</summary>

`34`. Both sides are text, so `+` joins them instead of adding. This lesson
is largely about not being caught by that.

</details>

**2.** After `name = "ada"` and `name.upper()`, what does `print(name)` show?

<details markdown>
<summary>Answer</summary>

`ada`. A method hands back a new string and leaves the original alone. To
keep the new one you have to point a name at it.

</details>

**3.** What does `int("30") + 1` give?

<details markdown>
<summary>Answer</summary>

`31`. `int()` turns the text into a number first.

</details>

## What & why

Every program so far has had its values written into it. Change the answer
and you edit the code. `input()` is where that stops: it's the point where a
program becomes about the person running it.

Three things to hold onto, and the third causes all the trouble:

- `input()` **stops the program and waits** until a line is typed.
- The text you pass it is a **prompt**, printed first. It's ordinary text,
  nothing clever.
- Whatever comes back is a **string**. Always. Even when the person typed
  `30`, what you get is `"30"`.

That third one is the single most common beginner bug in any language with a
prompt. The computer has no idea you wanted a number. You asked for a line of
text and a line of text is what you got.

Where you type the answer depends on where the code runs. In a terminal you
type it and press Enter. On this page, a box appears under the Run button as
soon as the code calls `input()`: put one line in it for each question the
code asks, then press Run.

## Syntax

```python
name = input("What is your name? ")
print(f"Hello, {name}")  # -> e.g. Hello, Ada
```

## Worked examples

### Example 1: what comes back is text

The same answer, treated two ways.

```python
age = input("How old are you? ")

print(type(age))  # -> <class 'int'>
print(int(age) + 1)  # -> e.g. 31
```

Press Run, type a number in the box, and look at the first line: it says
`str`, not `int`, however numeric your answer looked.

### Example 2: predict this one

No `input()` here, just printing. Decide what each line shows before you run
it.

```python
print("Ada", "Lovelace", 1815)
print("Ada", "Lovelace", sep="")
print("a", "b", sep=" | ")
print("no newline", end=" <- ")
print("same line")
```

<details markdown>
<summary>What it prints</summary>

```text
Ada Lovelace 1815
AdaLovelace
a | b
no newline <- same line
```

`print` takes as many values as you like, puts a space between them, and ends
with a newline. `sep` changes what goes between, `end` changes what goes
after. Four lines of code, four printed lines, except the last two, which
share one because `end` replaced the newline with an arrow.

</details>

### Example 3: turning an answer into a number

```python
pens = input("How many pens? ")
price = 1.5

print(f"That is £{int(pens) * price:.2f}")  # -> e.g. That is £4.50
```

`int()` for whole numbers, `float()` for anything with a decimal point. Do it
once, as soon as the answer arrives, rather than scattering `int()` through
the rest of the program.

### Example 4: making the answer readable

Working the answer out is half the job. A number dumped on a line is not an
answer anyone wants to read.

```python
total = 1234567.891

print(total)  # -> 1234567.891
print(f"{total:,.2f}")  # -> 1,234,567.89
print(f"{0.25:.0%}")  # -> 25%
print(f"{7 / 3:.1f}")  # -> 2.3
```

The part after the colon is a format spec. `.2f` means two decimal places,
`,` groups the thousands, `%` turns a fraction into a percentage. You will
reach for `:.2f` constantly the moment money is involved.

## Common mistakes

### Mistake 1: doing maths on the answer

```{.python notest}
age = input("How old are you? ")
print(age + 1)
```

```text
TypeError: can only concatenate str (not "int") to str
```

The answer is text, so `+` wanted more text. Python is not being difficult:
`"30" + 1` has no sensible meaning.

> **Fix:** convert first. `int(age) + 1`.

### Mistake 2: assuming the answer is a number at all

```{.python notest}
print(int("twelve"))
```

```text
ValueError: invalid literal for int() with base 10: 'twelve'
```

`int()` is strict, and a person at a keyboard can type anything. This is the
error you get when they type `twelve`, or `12 years`, or press Enter on an
empty line.

> **Fix:** checking the answer before converting needs lesson 05, so for now,
> know the error and what causes it.

### Mistake 3: nothing to read

```{.python notest}
name = input("What is your name? ")
```

```text
EOFError: EOF when reading a line
```

The code asked a question and there was no answer waiting. On this page that
means the box under the Run button was empty. In a terminal it happens when
input is piped in and runs out.

> **Fix:** type a line in the box, one for each `input()` the code calls.

### Mistake 4: joining text and a number with a plus

```{.python notest}
total = 12
print("Total: " + total)
```

```text
TypeError: can only concatenate str (not "int") to str
```

The same error as mistake 1, from the other direction, and it catches people
in `print` far more often.

```python
total = 12

print("Total:", total)  # -> Total: 12
print(f"Total: {total}")  # -> Total: 12
```

> **Fix:** a comma, or an f-string. Both are easier to read than the plus
> was going to be.

### Mistake 5: a prompt with nowhere to type

```python
name = input("What is your name?")
print(f"Hello, {name}")  # -> e.g. Hello, Ada
```

No error, it just looks wrong: the cursor sits hard against the question
mark. The prompt is printed exactly as written and nothing is added.

> **Fix:** end the prompt with a space. `input("What is your name? ")`.

## Exercises

The two that ask for code also live in `lessons/01-beginner/04_input_output/`.

**1. Predict.** What does this print?

```python
print("a", "b", "c", sep="-")
print("x", end="")
print("y")
print(f"{2 / 3:.2f}")
```

<details markdown>
<summary>Answer</summary>

```text
a-b-c
xy
0.67
```

Three lines of output from four `print` calls, because the `end=""` on the
second left the cursor where it was.

</details>

**2. Fix it.** This should greet the person and tell them their age next
year. It fails.

```{.python notest}
name = input("Name? ")
age = input("Age? ")
print("Hello " + name + ", next year you will be " + age + 1)
```

```text
TypeError: can only concatenate str (not "int") to str
```

<details markdown>
<summary>Answer</summary>

`age` is text, so `age + 1` is the error, and the whole line is hard to read
besides. An f-string does both jobs:

```python
name = input("Name? ")
age = input("Age? ")

print(f"Hello {name}, next year you will be {int(age) + 1}")
```

</details>

**3. Put it in order.** These lines ask for a price and print it with VAT
added at 20%. They're scrambled.

```{.python notest}
print(f"With VAT: £{with_vat:.2f}")
price = float(input("Price? "))
with_vat = price * 1.2
```

<details markdown>
<summary>Answer</summary>

```python
price = float(input("Price? "))
with_vat = price * 1.2
print(f"With VAT: £{with_vat:.2f}")  # -> e.g. With VAT: £12.00
```

Ask, work it out, print. Note `float` rather than `int`, because a price has
a decimal point in it.

</details>

**4. Write it.** Ask for someone's name and the town they live in, then print
one sentence using both. Put a space at the end of each prompt.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
name = input("What is your name? ")
town = input("Where do you live? ")

print(f"{name} lives in {town}.")  # -> e.g. Ada lives in London.
```

Two questions means two lines in the box under Run, one for each.

</details>

**5. Extend it.** Ask how many items someone is buying and the price of one,
then print the total as money, to two decimal places.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
count = int(input("How many? "))
price = float(input("Price each? "))

print(f"Total: £{count * price:.2f}")  # -> e.g. Total: £63.00
```

Converting as the answer arrives keeps the last line clean. `int` for a
count, `float` for money, and `:.2f` so 4.5 prints as `4.50`.

</details>

## My notes

<!--
Yours to write. What clicked, what didn't, what you'd tell yourself.
-->

- I kept expecting `input()` to notice that I had typed a number. It does not
  know anything about what I typed. It hands back the line as text, so the
  converting is my job, not its.

## Recap

- `input()` waits for a line and hands it back as a string, always, even when
  it looks like a number.
- Convert as soon as it arrives: `int()` for whole numbers, `float()` for
  decimals. `int("twelve")` raises `ValueError`.
- The prompt is ordinary text printed first, so end it with a space.
- `print` takes several values and puts a space between them. `sep` changes
  that, `end` changes what it finishes with.
- A format spec after a colon tidies numbers: `:.2f` for money, `:,` for
  thousands, `:.0%` for a percentage.

## Next

➡️ Next: **05 · Booleans & conditionals**, where a program starts making
choices instead of doing the same thing every time. Not written yet. Until
then, there's the [Stage 1 overview](index.md).
