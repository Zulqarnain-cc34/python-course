# 12 · Scope

> **In one sentence:** Scope is which names a line can see. A name assigned
> inside a function is local, gone when the function returns, and `global` is
> the only way around that.

## Warm-up

<!-- draws on: 01, 06, 07 -->

Three from earlier, and each one is about to matter more than it did.

**1.** In `def greet(name):`, what is `name`?

<details markdown>
<summary>Answer</summary>

The parameter: the name the function gives to whatever arrives. This lesson
is about where that name exists, and the answer is inside the function only.

</details>

**2.** What does Python do when it meets a name it has never been given a
value for?

<details markdown>
<summary>Answer</summary>

It stops with `NameError`. Half of this page is about a name that exists
somewhere and still cannot be seen from where you are standing.

</details>

**3.** After a `for` loop over `range(3)` finishes, does the loop variable
still exist?

<details markdown>
<summary>Answer</summary>

Yes, and it still holds the last value it had. A loop does not make a scope,
which surprises people who expect it to.

</details>

## What & why

Here is the problem. You write a function, give something a name inside it,
and then outside the function Python says that name does not exist:

```{.python notest}
def total_up():
    total = 6


total_up()
print(total)
```

```text
NameError: name 'total' is not defined
```

`total` was real. It had a value. It is simply not there any more, and that
is on purpose.

**Scope** is the answer to "which names can this line see". Every time a
function runs, Python gives it a fresh, empty set of names, with the
parameters filled in. Names created in there belong to that run of that
function. When it returns, they go.

That sounds like a restriction and it is the opposite. It means you can call
a variable `total` inside a function without first checking whether some
other part of the program already uses that name, and two functions written
by two people cannot tread on each other.

When Python meets a name, it looks in three places, in this order:

- **Local**, the names belonging to the function that is running.
- **Global**, the names at the top level of the file.
- **Built-in**, the names Python itself provides, such as `print` and `len`.

The first one that has the name wins, and that is the whole rule. Reading
outwards like that is allowed and ordinary. Assigning is where it gets
interesting, and that is the next few examples.

There is a fourth place, for a function written inside another function. It
hardly ever comes up until you meet decorators, so it is left until then.

## Syntax

```python
message = "outside"


def show():
    print(message)  # -> outside


show()
```

## Worked examples

### Example 1: two functions, the same name inside both

```python
def doubled(number):
    answer = number * 2
    return answer


def tripled(number):
    answer = number * 3
    return answer


print(doubled(5))  # -> 10
print(tripled(5))  # -> 15
```

Both functions have an `answer` and neither one has ever heard of the other.
This is what scope buys you, and you have been relying on it since
[lesson 07](../01-beginner/07-functions.md) without having to think about
it.

### Example 2: reading a name from outside

```python
greeting = "Hello"


def greet(name):
    print(f"{greeting}, {name}!")  # -> Hello, Ada!


greet("Ada")
```

`greeting` is not local and not a parameter, so Python looks outwards, finds
it at the top of the file and uses it. No keyword, no ceremony.

### Example 3: predict this one

Decide what both lines print before you press Run.

```python
score = 10


def bump():
    score = 99
    print(score)


bump()
print(score)
```

<details markdown>
<summary>What it prints</summary>

```text
99
10
```

The `score` inside `bump` is a brand new local name that happens to be
spelled the same. Assigning to it made it, and it went when the function
returned. The `score` at the top of the file was never touched.

</details>

### Example 4: `global`, and why it is a last resort

```python
total = 0


def add(amount):
    global total
    total = total + amount


add(5)
add(7)

print(total)  # -> 12
```

`global total` tells Python that `total` in this function means the one at
the top of the file, so assigning to it changes that one. It does what it
says.

It is still usually the wrong answer. A function that reaches out and changes
things cannot be read on its own, cannot be tested on its own, and gives you
nothing back to look at. The same job done with a parameter and a `return`:

```python
def added(total, amount):
    return total + amount


total = 0
total = added(total, 5)
total = added(total, 7)

print(total)  # -> 12
```

Longer by a line, and now the function is a thing you can read, call twice
and trust.

### Example 5: changing is not assigning

This is the part that looks like a contradiction.

```python
prices = {"tea": 2}


def add_price(name, cost):
    prices[name] = cost


add_price("coffee", 3)

print(sorted(prices))  # -> ['coffee', 'tea']
print(prices["coffee"])  # -> 3
```

No `global`, and the dictionary outside the function changed anyway.

`prices[name] = cost` does not assign to the name `prices`. It looks `prices`
up, finds the dictionary outside, and changes that dictionary. Scope is about
names, not about values. A list behaves the same way, and `prices = {}` would
not have, because that is an assignment and would have made a local.

## Common mistakes

### Mistake 1: using a function's name after it has finished

```{.python notest}
def count_words(sentence):
    words = sentence.split()


count_words("one two three")
print(len(words))
```

```text
NameError: name 'words' is not defined
```

The function ran, `words` existed while it ran, and it is gone. Nothing was
handed back, so nothing is left.

> **Fix:** `return words`, then `words = count_words("one two three")`. Cause
> 4 on [`NameError: name 'x' is not defined`](../errors/nameerror.md) is this
> exact mistake.

### Mistake 2: reading a name you also assign to

```{.python notest}
score = 10


def bump():
    score = score + 1


bump()
```

```text
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

This one looks impossible: `score` is right there at the top of the file, and
the line reads it before assigning. Python decides whether a name is local by
looking at the whole function before running any of it, and `score` is
assigned somewhere in there, so `score` is local everywhere in there,
including on the right-hand side. At that moment the local one has no value
yet.

> **Fix:** pass it in and give it back, so `def bump(score): return score + 1`.
> If it really has to be the outer one, `global score`. Both, and why the
> message reads the way it does, on
> [`UnboundLocalError`](../errors/unboundlocalerror.md).

### Mistake 3: using a built-in name for your own variable

```{.python notest}
list = [3, 1, 2]

print(list("abc"))
```

```text
TypeError: 'list' object is not callable
```

`list` was a built-in you could call to make a list. Now it is your list,
because local and global names are both looked at before the built-ins. The
error arrives later, on the line that tries to call it, which is why it is
confusing.

> **Fix:** name it after what is in it. `numbers`, `items`, `scores`. The same
> goes for `str`, `dict`, `sum`, `id`, `type` and `input`.

### Mistake 4: expecting a loop or an `if` to make a scope

```python
for number in range(3):
    squared = number * number

print(number)  # -> 2
print(squared)  # -> 4
```

There is no error here, which is the point. Functions make new scopes; a
loop body and an `if` body do not, so both names outlive the block and keep
their last values.

> **Fix:** nothing to fix. Just do not count on a name being fresh because the
> loop it was in has ended.

### Mistake 5: using `global` to move data around

```{.python notest}
answer = 0


def ask():
    global answer
    answer = 42


def report():
    print(answer)
```

No error, and that is what makes it a habit. Two functions now have to be
called in the right order, and neither one says so. Reading `report()` tells
you nothing about where `answer` came from.

> **Fix:** `return` it from one and pass it to the other. If several functions
> really do share state, that is what a class is for, in lesson 19.

## Exercises

The two that ask for code also live in
`lessons/02-intermediate/12_scope/`.

**1. Predict.** What does this print?

```python
name = "Ada"


def rename():
    name = "Grace"


rename()
print(name)
```

<details markdown>
<summary>Answer</summary>

```text
Ada
```

`rename` made a local `name`, used it for nothing and dropped it. The one at
the top of the file never changed.

</details>

**2. Fix it.** This should count up to the number it is given.

```{.python notest}
running = 0


def add_up(limit):
    for number in range(1, limit + 1):
        running = running + number


add_up(4)
print(running)
```

```text
UnboundLocalError: cannot access local variable 'running' where it is not associated with a value
```

<details markdown>
<summary>Answer</summary>

`running` is assigned inside the function, so it is local, and the first line
of the loop reads it before it has a value. Keep the total local and hand it
back:

```python
def add_up(limit):
    running = 0
    for number in range(1, limit + 1):
        running = running + number
    return running


print(add_up(4))  # -> 10
```

</details>

**3. Put it in order.** These lines print a greeting built from a name
defined outside the function. They're scrambled.

```{.python notest}
print(welcome("Ada"))
    return f"{greeting}, {name}!"
greeting = "Hello"
def welcome(name):
```

<details markdown>
<summary>Answer</summary>

```python
greeting = "Hello"


def welcome(name):
    return f"{greeting}, {name}!"


print(welcome("Ada"))  # -> Hello, Ada!
```

The `def` has to come before the call, and `greeting` has to have a value by
the time `welcome` runs. Here it is set before either, which is the ordinary
way round.

</details>

**4. Write it.** Write a function `biggest` that takes a list of numbers and
returns the largest, without using a name from outside the function.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
def biggest(numbers):
    best = numbers[0]
    for number in numbers:
        if number > best:
            best = number
    return best


print(biggest([3, 9, 4]))  # -> 9
```

`best` is local, so calling `biggest` twice cannot go wrong, and nothing
outside the function needs to exist first.

</details>

**5. Extend it.** Take example 4's `add` and rewrite it so it needs no
`global`: a function that takes a running total and an amount and returns the
new total. Print the total after adding 5 and then 7.

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

<details markdown>
<summary>Solution</summary>

```python
def added(total, amount):
    return total + amount


total = added(0, 5)
total = added(total, 7)

print(total)  # -> 12
```

</details>

## Recap

- A function gets a fresh set of names every time it runs, and they go when
  it returns.
- Python looks for a name in the local names, then the file's, then its own
  built-ins, and takes the first match.
- Reading an outer name from inside a function is fine and needs no keyword.
- Assigning to a name anywhere in a function makes it local for the whole
  function, which is what produces `UnboundLocalError`.
- `global` lets a function assign to a name at the top of the file. A
  parameter and a `return` are nearly always better.
- Changing a list or dictionary from inside a function is not assigning, so
  it works without `global`. Scope is about names.
- A loop body and an `if` body are not scopes.

## Next

➡️ Next: [13 · Modules & packages](13-modules.md), where names start coming
from other files altogether.
