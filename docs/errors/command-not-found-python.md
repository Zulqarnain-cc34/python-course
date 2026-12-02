<!-- description: command not found: python. Why python3 works but python does
not, what to type on macOS, Linux and Windows, and how to stop guessing. -->

# command not found: python

```text
$ python hello.py
command not found: python
```

**What it means.** This one is not from Python — it is your shell saying there
is no program called `python` on your `PATH`. Python may well be installed; the
command is just spelled differently on your system.

## What to type instead

| System | Command | Why |
|---|---|---|
| macOS, Linux | `python3 hello.py` | `python` was Python 2 for decades, so Python 3 took a new name and most systems never added a plain `python` |
| Windows | `py hello.py` | the Python launcher, installed with Python itself |
| Any, inside a uv project | `uv run python hello.py` | runs the version the project pins, whatever the system has |

Check what you have:

```text
python3 --version
py --version
```

One of those prints something like `Python 3.14.10`. That is the command to use.

## Related failures with the same cause

- **`python: command not found` on Windows** — Python was installed without
  *Add python.exe to PATH* ticked. Re-run the installer and tick it, or use
  `py`.
- **`pip: command not found`** — same problem, same shape of fix: use
  `python3 -m pip` instead of `pip`, which works whenever `python3` does.
- **The wrong Python runs** — `python --version` says 2.7. Ignore it and use
  `python3`.

## Stop guessing: let the project decide

Installing Python globally and remembering which command is which gets old
fast. A project manager pins the version per project, so the command is the
same everywhere:

```text
uv run python hello.py
```

This course uses [uv](https://docs.astral.sh/uv/) for exactly that reason, and
the version it pins lives in the repository's `.python-version`.

## Related

- [`IndentationError`](indentationerror.md)
- All of them: [Python error messages, explained](index.md)

**Covered in** [00 · Setup & running Python](../01-beginner/00-setup.md#mistake-1-python-is-not-the-python-you-think).
