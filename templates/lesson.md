# NN · Lesson title

<!--
How to use this template:
1. Copy it to docs/0X-stage/NN-slug.md (e.g. docs/01-beginner/06-loops.md).
2. Replace every comment with real content and delete the comments.
3. Add the page to `nav` in mkdocs.yml and turn its line in the stage
   index.md into a link.
4. Put exercises.py and solutions.py in lessons/0X-stage/NN_slug/.
Every ```python block on this page is run by the test suite. Fence code that
must not run (pseudo-code, deliberate errors) as ```{.python notest} or ```text.
-->

> **In one sentence:** <!-- the whole idea, as simply as possible -->

## Warm-up

<!--
Two or three one-line questions from EARLIER lessons, not this one. Answers
hidden, so the reader has to try before checking. Bringing old material back
is what makes it stick, and it costs three lines to write.
-->

**1.** <!-- question -->

<details markdown>
<summary>Answer</summary>

<!-- answer -->

</details>

## What & why

<!--
The concept in plain words, for someone who has never seen it.
Then an everyday analogy, then why it matters: what problem it solves.

Where the hard part is what the computer is holding in memory (variables,
lists, mutability, functions, scope), link the example on Python Tutor so the
reader can watch it run:
https://pythontutor.com/visualize.html#code=<url-encoded code>&py=3
-->

## Syntax

<!-- The smallest possible example that shows the shape of the code. -->

```python
# smallest example here
```

## Worked examples

<!--
2-4 runnable examples, from simple to realistic. Each gets a short heading
(###), one line saying what it shows, and `# -> output` comments.

Make at least one of them predict-first: drop the `# ->` comments, ask the
reader what it prints, and hide the answer in a <details> block holding a
fenced `text` block. The test suite checks that hidden answer the same way
it checks a comment, so it cannot drift. Example:

### Example 2: predict this one

Before you press Run, decide what you think it prints.

```python
print(2 + 3)
```

<details markdown>
<summary>What it prints</summary>

```text
5
```

</details>
-->

### Example 1: a short descriptive title

```python
print("example")  # -> example
```

## Common mistakes

<!--
The bugs people actually hit. For each one: the wrong code, what happens,
and the fix. Code that crashes on purpose must be fenced as `{.python notest}`.
-->

### Mistake 1: what goes wrong

```{.python notest}
# the wrong version
```

> **Fix:** <!-- the right version and why it works -->

## Exercises

<!--
Five exercises, one of each shape. Writing from scratch is the hardest shape
and should not be the only one: ordering scrambled lines teaches the same
thing at lower cognitive load, and fixing broken code teaches reading.

1. Predict. What does this print? No typing.
2. Fix. Code with one of this lesson's mistakes in it.
3. Order. Correct lines, scrambled, to arrange. Answer hidden.
4. Write. From scratch.
5. Extend. Take a worked example somewhere new.

The writing and extending ones have no code block of their own, so give them
an editor to work in, between the prompt and the <details>. It is framed like
a code block, because that is what it is:

<div class="pc-try">Write your answer on the website, where this box runs it.</div>

The ones built on a code block (predict, fix, order) need no editor: that
block already carries Run and Edit, and Edit turns it into a highlighted
editable copy. A second box beside it would only show the same code twice.

The text inside the div is what GitHub shows, since no script runs there.

The write-from-scratch ones also live in
lessons/0X-stage/NN_slug/exercises.py so readers can run them in an editor.
-->

**1. Exercise title.** What to do.

<details markdown>
<summary>Solution</summary>

```python
# solution here
```

</details>

## My notes

<!--
Written by me, in my own words: what clicked, what confused me,
what I'd tell myself if I had to learn this again.
-->

## Recap

<!-- 3–5 bullet points: the cheat sheet to revise from. -->

- Point one

## Next

<!-- Link to the next lesson. -->

➡️ Next: [NN · Next lesson](NN-next-lesson.md)
