<!-- description: command not found: python. Why python3 works when python
doesn't, what to type on macOS, Linux and Windows, and how to stop guessing. -->

# command not found: python

```text
$ python hello.py
command not found: python
```

**What it means.** This one isn't from Python. It's your shell telling you
there's no program called `python` on your `PATH`. Python is probably
installed. The command is just spelled differently on your system.

## What to type instead

| System | Command | Why |
|---|---|---|
| macOS, Linux | `python3 hello.py` | `python` meant Python 2 for decades, so Python 3 took a new name and most systems never added a plain `python` back |
| Windows | `py hello.py` | the Python launcher, which the installer puts there for you |
| Any, inside a uv project | `uv run python hello.py` | runs the version the project pins, whatever the system has |

Check what you've got:

```text
python3 --version
py --version
```

One of those prints something like `Python 3.14.10`. Use that command.

## Related failures with the same cause

- **`python: command not found` on Windows.** Python was installed without
  *Add python.exe to PATH* ticked. Run the installer again and tick it, or
  just use `py`.
- **`pip: command not found`.** Same problem, same shape of fix. Use
  `python3 -m pip`, which works anywhere `python3` works.
- **The wrong Python runs.** `python --version` says 2.7. Leave it alone and
  use `python3`.

## Stop guessing: let the project decide

Installing Python globally and then remembering which command is which gets
old fast. A project manager pins a version per project, so the command stays
the same wherever you are:

```text
uv run python hello.py
```

That's why this course uses [uv](https://docs.astral.sh/uv/). The version it
pins lives in the repository's `.python-version`.

## Related

- [`IndentationError`](indentationerror.md)
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-1-python-is-not-the-python-you-think).
