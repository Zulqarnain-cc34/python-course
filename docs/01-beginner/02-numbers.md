# 02 · Numbers & operators

> **In one sentence:** Python does arithmetic with two kinds of number, whole
> and decimal, and most of the surprises come from the difference between
> them.

## Warm-up

Three from the last two lessons.

**1.** What does `type(4.5)` print?

<details markdown>
<summary>Answer</summary>

`<class 'float'>`. A number with a decimal point is a float.

</details>

**2.** Why does Python refuse `100 = total`?

<details markdown>
<summary>Answer</summary>

Assignment runs right to left. The name goes on the left, the value on the
right: `total = 100`.

</details>

**3.** You assigned `total` but wrote `print(Total)`. What happens?

<details markdown>
<summary>Answer</summary>

`NameError: name 'Total' is not defined. Did you mean: 'total'?` Names are
case-sensitive.

</details>

## What & why

Python has seven arithmetic operators and you already know five of them from
school. The two you don't are the ones that do most of the work in real
programs.

| Operator | Does | Example |
|---|---|---|
| `+` `-` `*` | add, subtract, multiply | `3 * 4` is `12` |
| `/` | divide | `7 / 2` is `3.5` |
| `//` | divide and throw away the fraction | `7 // 2` is `3` |
| `%` | the remainder after dividing | `7 % 2` is `1` |
| `**` | to the power of | `2 ** 10` is `1024` |

`//` and `%` come up constantly once you start writing programs: splitting
something into equal groups and seeing what's left over, checking whether a
number is even, turning 200 seconds into 3 minutes and 20 seconds.

The other thing to hold onto is that Python has two kinds of number, and they
behave differently. An `int` is a whole number and it is exact, with no upper
limit worth worrying about. A `float` has a decimal point and it is
*approximate*, because a fixed number of binary digits cannot represent every
decimal fraction. That one sentence explains nearly every arithmetic surprise
in this lesson.

## Syntax

```python
print(10 + 3)  # -> 13
print(10 / 3)  # -> 3.3333333333333335
```

## Worked examples

### Example 1: the three ways to divide

Decide what each line prints before you run it.

```python
print(7 / 2)
print(7 // 2)
print(7 % 2)
```

<details markdown>
<summary>What it prints</summary>

```text
3.5
3
1
```

`/` gives the full answer as a float. `//` gives how many whole 2s fit into
7. `%` gives what's left over. Together, `//` and `%` are the question "how
many, and how much is left" that you'd answer with long division.

</details>

### Example 2: splitting things up

```python
seconds = 200

print(seconds // 60)  # -> 3
print(seconds % 60)  # -> 20
print(f"{seconds // 60}m {seconds % 60}s")  # -> 3m 20s
```

The `f"..."` is an f-string, which drops values into text. Lesson 03 covers
them properly; this is just a preview so the output reads nicely.

### Example 3: whole numbers are exact, decimals are not

```python
print(2**100)  # -> 1267650600228229401496703205376
print(0.1 + 0.2)  # -> 0.30000000000000004
```

The first line is exact. Python's integers grow as large as your memory
allows, so there's no overflow to design around.

The second line is not a bug, and it isn't Python's fault. `0.1` cannot be
written exactly in binary any more than a third can be written exactly in
decimal. You get the closest available value, and the tiny error shows up
when you add two of them. Every language with floats does this.

### Example 4: brackets beat memory

```python
print(2 + 3 * 4)  # -> 14
print((2 + 3) * 4)  # -> 20
```

Python follows the usual order: `**` first, then `*` `/` `//` `%`, then `+`
`-`. You don't have to memorise it. Brackets cost nothing and say what you
meant.

## Common mistakes

### Mistake 1: expecting `/` to give a whole number

```python
print(10 / 2)  # -> 5.0
print(type(10 / 2))  # -> <class 'float'>
```

`/` always produces a float, even when the division is exact. It bites when
you use the result as a position or a count, which have to be whole.

> **Fix:** use `//` when you want a whole number: `10 // 2` is `5`.

### Mistake 2: `//` rounds down, not towards zero

```python
print(7 // 2)  # -> 3
print(-7 // 2)  # -> -4
```

Most people expect `-3`. Floor division goes *down* to the next whole number,
and down from -3.5 is -4, not -3.

> **Fix:** if you want to chop the fraction off instead, use `int(-7 / 2)`,
> which gives `-3`.

### Mistake 3: comparing floats with `==`

```python
print(0.1 + 0.2 == 0.3)  # -> False
print(0.1 + 0.2)  # -> 0.30000000000000004
```

The two sides really are different numbers, by a hair. Asking whether two
floats are exactly equal almost always ends like this.

> **Fix:** compare with a tolerance. `round(0.1 + 0.2, 2) == 0.3` is `True`,
> and the standard library has `math.isclose` for the general case.

### Mistake 4: `round` doesn't round the way you were taught

```python
print(round(2.5))  # -> 2
print(round(3.5))  # -> 4
print(round(2.675, 2))  # -> 2.67
```

Two surprises in three lines. Python rounds a trailing `.5` to the nearest
*even* number, which stops a long column of numbers drifting upwards. And
`2.675` is really `2.67499...` once it's a float, so it rounds down.

> **Fix:** nothing to fix, but know it before you use `round` for money.
> Money belongs in `decimal.Decimal`, or in whole pence as an `int`.

### Mistake 5: text that looks like a number

```{.python notest}
age = "30"
print(age + 1)
```

```text
TypeError: can only concatenate str (not "int") to str
```

`"30"` is text. Anything typed by a user arrives as text, even when it looks
numeric.

```python
age = "30"
print(int(age) + 1)  # -> 31
```

And `int()` is strict about what it accepts:

```{.python notest}
print(int("3.5"))
```

```text
ValueError: invalid literal for int() with base 10: '3.5'
```

> **Fix:** `int()` for whole numbers, `float()` for decimals. `float("3.5")`
> works fine.

## Exercises

The two that ask for code also live in `lessons/01-beginner/02_numbers/`.

**1. Predict.** What does this print?

```python
print(9 // 4)
print(9 % 4)
print(9 / 4)
print(2**3**2)
```

<details markdown>
<summary>Answer</summary>

```text
2
1
2.25
512
```

The last one catches people. `**` groups from the right, so it's `2 ** 9`,
not `8 ** 2`. Brackets if you meant the other one.

</details>

**2. Fix it.** This should print how many whole minutes are in 200 seconds.
It prints `3.3333333333333335`.

```python
seconds = 200
print(seconds / 60)  # -> 3.3333333333333335
```

<details markdown>
<summary>Answer</summary>

`/` keeps the fraction. Whole minutes means floor division:

```python
seconds = 200
print(seconds // 60)  # -> 3
```

</details>

**3. Put it in order.** These lines turn a price in pence into pounds and
pence and print it. They're scrambled.

```{.python notest}
print(f"£{pounds}.{pence:02d}")
total_pence = 1250
pence = total_pence % 100
pounds = total_pence // 100
```

<details markdown>
<summary>Answer</summary>

```python
total_pence = 1250
pounds = total_pence // 100
pence = total_pence % 100
print(f"£{pounds}.{pence:02d}")  # -> £12.50
```

The value comes first, then the two calculations that use it, then the
print. `:02d` pads the pence to two digits, so 5p shows as `05`.

</details>

**4. Write it.** A recipe serves 4 and needs 350 grams of flour. Work out and
print the flour needed for 7 people, rounded to one decimal place.

<details markdown>
<summary>Solution</summary>

```python
flour_for_4 = 350
per_person = flour_for_4 / 4
print(round(per_person * 7, 1))  # -> 612.5
```

</details>

**5. Extend it.** Take a number of seconds and print it as hours, minutes and
seconds. Check it with 3725, which is 1 hour 2 minutes 5 seconds.

<details markdown>
<summary>Solution</summary>

```python
total = 3725

hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60

print(f"{hours}h {minutes}m {seconds}s")  # -> 1h 2m 5s
```

Each step takes what's left over from the one before, which is `%` doing the
work and `//` reading off the answer.

</details>

## My notes

<!--
Yours to write. What clicked, what didn't, what you'd tell yourself.
-->

- The thing I got stuck on was not the operators, it was the difference
  between typing into the shell and running a file. The shell answers every
  line you type. A file runs the whole thing and only shows what you print.
- `//` and `%` make sense as a pair rather than two separate operators. One
  is how many fit, the other is what is left over.
- `0.1 + 0.2` not being `0.3` is the one to remember. Nothing is broken,
  that is just what you get when a decimal has to be stored in binary.
- `/` always hands back a float, even when it divides evenly. `10 / 2` is
  `5.0` and not `5`.

## Recap

- `/` divides and always gives a float. `//` gives the whole part, `%` gives
  the remainder.
- `//` rounds down, so `-7 // 2` is `-4`.
- `int` is exact and unbounded. `float` is approximate, so `0.1 + 0.2` isn't
  quite `0.3` and floats shouldn't be compared with `==`.
- `round` goes to the nearest even on a tie, and money belongs in whole pence
  or `decimal.Decimal`.
- `int("30")` converts text to a number. `int("3.5")` raises `ValueError`.

## Next

➡️ Next: **03 · Strings**, where text stops being something you only print.
Not written yet. Until then, there's the [Stage 1 overview](index.md).
