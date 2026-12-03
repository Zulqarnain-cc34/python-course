"""Keep pytest from importing the lesson scripts.

These are files for a reader to open and run, not test modules. Collecting
them imports them, which runs them: lesson 04's solutions ask questions, so
importing it reads from a stdin that pytest has already taken away.

They are still checked. test_lesson_solutions runs each solutions.py as its
own process, with answers fed in.
"""

collect_ignore_glob = ["*/*/*.py"]
