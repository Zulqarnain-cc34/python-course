# Glossary

The words people use as if you already know them, explained the way you'd
explain them out loud.

| Term | What it means |
|---|---|
| [argument](01-beginner/07-functions.md) | The actual value you hand to a function when you call it: in `print("hi")`, `"hi"` is the argument. |
| [assignment](01-beginner/01-variables.md) | Giving a name to a value, with `=`. `age = 30` is an assignment; it is not a comparison. |
| attribute | Something that belongs to an object, reached with a dot: `path.name`. |
| [boolean](01-beginner/05-conditionals.md) | A value that is either `True` or `False`, the type decisions are made of. |
| [call](01-beginner/07-functions.md) | Running a function, written with brackets: `len(items)` calls `len`. Without brackets you have the function itself, not its result. |
| class | A template for making objects that share the same data and behaviour. |
| comment | Text Python ignores, starting with `#`. For the humans reading the code. |
| [dictionary](01-beginner/10-dictionaries.md) | A collection that stores values under keys you choose, so you look things up by name rather than by position. |
| exception | Python's way of saying something went wrong, as an object it raises: `ValueError`, `KeyError`. |
| expression | Any piece of code that produces a value: `2 + 3`, `name.upper()`. |
| [f-string](01-beginner/03-strings.md) | A string with values dropped into it, marked with an `f`: `f"Hello, {name}"`. |
| [global](02-intermediate/12-scope.md) | A name at the top level of a file, outside every function. The `global` keyword is what lets a function assign to one. |
| [function](01-beginner/07-functions.md) | A named piece of work you can run again, defined with `def`. |
| [immutable](01-beginner/03-strings.md) | Can't be changed once it's made. Strings, numbers and tuples are immutable, so changing one really means making a new one. |
| [import](02-intermediate/13-modules.md) | Loading code from somewhere else so you can use it: `import sys`. |
| [indentation](01-beginner/05-conditionals.md) | The spaces at the start of a line. In Python they aren't style. They're what says which lines belong inside an `if`, a loop or a function. |
| [interpreter](01-beginner/00-setup.md) | The program that reads your Python and does it, line by line. "Python" usually means this. |
| [iterable](01-beginner/06-loops.md) | Anything you can loop over: a list, a string, a file, a range. |
| [key](01-beginner/10-dictionaries.md) | The name you store a value under in a dictionary. |
| [list](01-beginner/08-lists.md) | An ordered, changeable collection, written `[1, 2, 3]`. |
| [method](01-beginner/03-strings.md) | A function that belongs to an object and is called on it: `"abc".upper()`. |
| [module](02-intermediate/13-modules.md) | One `.py` file of code, seen from the outside. `sys` is a module. |
| mutable | Can be changed in place after it's made. Lists, dictionaries and sets are mutable. |
| [`None`](01-beginner/07-functions.md) | The value Python uses for "nothing here". A function with no `return` gives back `None`. |
| object | Any value in Python, with its own type, data, and methods. Everything is one. |
| [package](02-intermediate/13-modules.md) | A folder of modules, or something installable from PyPI. |
| [parameter](01-beginner/07-functions.md) | The name a function gives to an incoming value, in its `def` line. The argument is what arrives; the parameter is what it is called inside. |
| [REPL](01-beginner/00-setup.md) | The interactive shell: read, evaluate, print, loop. The `>>>` prompt. |
| [`return`](01-beginner/07-functions.md) | What a function sends back to whoever called it. |
| [scope](02-intermediate/12-scope.md) | Which names a line of code can see. A name made inside a function is local to it and gone when it returns. |
| [script](01-beginner/00-setup.md) | A `.py` file you run from start to finish. |
| `self` | Inside a class, the object the method was called on. |
| [standard library](02-intermediate/13-modules.md) | The two hundred modules that arrive with Python itself, `math` and `json` among them. Nothing to install. |
| statement | A line that does something rather than producing a value: an assignment, an `if`, a `for`. |
| [string](01-beginner/03-strings.md) | Text, in quotes: `"hello"`. |
| syntax error | Code Python can't even read, so nothing runs at all. Different from an error that happens once the program is already going. |
| traceback | The report Python prints when an exception is not handled. Read it from the bottom: the last line is the actual problem. |
| [type](01-beginner/01-variables.md) | What kind of value something is: `int`, `str`, `list`. `type(x)` tells you. |
| [variable](01-beginner/01-variables.md) | A name pointing at a value. The name doesn't hold the value, it just refers to it. |
| virtual environment | A private folder of installed packages for one project, so projects cannot break each other. |
