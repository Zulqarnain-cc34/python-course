# Glossary

The words people use as if you already know them, explained the way you'd
explain them out loud.

| Term | What it means |
|---|---|
| argument | The actual value you hand to a function when you call it: in `print("hi")`, `"hi"` is the argument. |
| assignment | Giving a name to a value, with `=`. `age = 30` is an assignment; it is not a comparison. |
| attribute | Something that belongs to an object, reached with a dot: `path.name`. |
| boolean | A value that is either `True` or `False`, the type decisions are made of. |
| call | Running a function, written with brackets: `len(items)` calls `len`. Without brackets you have the function itself, not its result. |
| class | A template for making objects that share the same data and behaviour. |
| comment | Text Python ignores, starting with `#`. For the humans reading the code. |
| dictionary | A collection that stores values under keys you choose, so you look things up by name rather than by position. |
| exception | Python's way of saying something went wrong, as an object it raises: `ValueError`, `KeyError`. |
| expression | Any piece of code that produces a value: `2 + 3`, `name.upper()`. |
| f-string | A string with values dropped into it, marked with an `f`: `f"Hello, {name}"`. |
| function | A named piece of work you can run again, defined with `def`. |
| immutable | Can't be changed once it's made. Strings, numbers and tuples are immutable, so changing one really means making a new one. |
| import | Loading code from somewhere else so you can use it: `import sys`. |
| indentation | The spaces at the start of a line. In Python they aren't style. They're what says which lines belong inside an `if`, a loop or a function. |
| interpreter | The program that reads your Python and does it, line by line. "Python" usually means this. |
| iterable | Anything you can loop over: a list, a string, a file, a range. |
| key | The name you store a value under in a dictionary. |
| list | An ordered, changeable collection, written `[1, 2, 3]`. |
| method | A function that belongs to an object and is called on it: `"abc".upper()`. |
| module | One `.py` file of code, seen from the outside. `sys` is a module. |
| mutable | Can be changed in place after it's made. Lists, dictionaries and sets are mutable. |
| `None` | The value Python uses for "nothing here". A function with no `return` gives back `None`. |
| object | Any value in Python, with its own type, data, and methods. Everything is one. |
| package | A folder of modules, or something installable from PyPI. |
| parameter | The name a function gives to an incoming value, in its `def` line. The argument is what arrives; the parameter is what it is called inside. |
| REPL | The interactive shell: read, evaluate, print, loop. The `>>>` prompt. |
| `return` | What a function sends back to whoever called it. |
| script | A `.py` file you run from start to finish. |
| `self` | Inside a class, the object the method was called on. |
| statement | A line that does something rather than producing a value: an assignment, an `if`, a `for`. |
| string | Text, in quotes: `"hello"`. |
| syntax error | Code Python can't even read, so nothing runs at all. Different from an error that happens once the program is already going. |
| traceback | The report Python prints when an exception is not handled. Read it from the bottom: the last line is the actual problem. |
| type | What kind of value something is: `int`, `str`, `list`. `type(x)` tells you. |
| variable | A name pointing at a value. The name doesn't hold the value, it just refers to it. |
| virtual environment | A private folder of installed packages for one project, so projects cannot break each other. |
