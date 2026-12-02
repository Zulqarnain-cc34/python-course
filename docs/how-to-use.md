<!-- description: Set up Python and uv, run the course examples, check your
answers against the test suite, and read the lessons offline or as a site. -->

# How to use this course

## 1. Install Python

You need **Python 3.12 or newer**. Check what you have:

```text
python3 --version
```

If it's older (or missing), download it from
[python.org/downloads](https://www.python.org/downloads/).

## 2. Get the code

```text
git clone https://github.com/Zulqarnain-cc34/python-course.git
cd python-course
```

This project uses [uv](https://docs.astral.sh/uv/) to manage Python and tools.
Install it, then set everything up with one command:

```text
uv sync
```

## 3. Run an example

Every code block in these lessons is real, runnable Python. Copy it into a
file, or paste it into the interactive shell (`python3`), and run it:

```python
print("Hello, Python!")  # -> Hello, Python!
```

The `# -> ...` comment shows what that line prints, so you can check your
own result without running anything.

Some examples hide their output instead. Those ask you to work out what they
print before you press Run, with the answer folded away underneath. Guessing
first and being wrong teaches more than reading the answer, so it's worth the
few seconds.

Or just press **Run** under any example. That starts a real Python
interpreter inside your browser. No account, no install, and nothing you type
is sent anywhere. The first Run pulls down about 6 MB and takes a few
seconds, then your browser keeps it, so everything after that is instant on
every page. Never press Run and none of it is downloaded at all. **Edit** lets you change the code first, which is the
fastest way to learn: break an example on purpose and see what Python says.

Try it on the *Common mistakes* examples too. Those are meant to fail, and
watching the real error turn up is the point of them.

When an example calls `input()`, a box turns up for whatever you'd have
typed, one line per call. Leave it empty and Python raises `EOFError`, which
is what a real program gets when there's nothing to read.

## 4. How each lesson is laid out

Every lesson has the same nine sections, so you always know where to look.

| Section | What's in it |
|---|---|
| **Warm-up** | A few questions on earlier lessons, to bring them back |
| **What & why** | The idea in plain words, with an everyday analogy |
| **Syntax** | The smallest example that shows the shape of the code |
| **Worked examples** | Runnable examples, each commented with its output |
| **Common mistakes** | The bugs people actually hit, and how to spot them |
| **Exercises** | Practice, from easy to harder, with hidden solutions |
| **My notes** | The author's own takeaways from learning this |
| **Recap** | A short cheat sheet for revision |
| **Next** | Where to go next |

Exercise files you can edit live in `lessons/`, next to their solutions.

## 5. Check your work

The repo checks itself:

```text
uv run pytest
```

That one command does five things:

1. runs every `python` block on every page,
2. compares each `# -> value` comment with what the code actually prints,
3. runs each lesson's `solutions.py`,
4. checks that every lesson page still has all nine sections, in order,
5. checks that every code fence uses syntax both the site and the test
   runner understand.

The buttons on this site are checked separately, in a real browser:

```text
uv run pytest -m browser
```

That one presses Run on the examples, types into the shell and the exercise
boxes, and compares what comes back. It needs a browser
(`uv run playwright install chromium`) and about fifteen seconds.

Blocks that are meant to fail, like the deliberate errors in *Common
mistakes*, are fenced as `{.python notest}` and skipped.

## 6. Read it as a website

```text
uv run mkdocs serve
```

Then open <http://127.0.0.1:8000> in your browser.
