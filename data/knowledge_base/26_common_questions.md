# Common Python Questions and Answers

## What is Python?
Python is a high-level, interpreted, general-purpose programming language created by Guido van Rossum and first released in 1991. Python emphasizes code readability with its use of significant indentation. It supports multiple programming paradigms: procedural, object-oriented, and functional.

## Why use Python?
Python is popular because of its simple syntax, large standard library, active community, cross-platform compatibility, and wide range of applications from web development to data science and machine learning.

## Mutable vs Immutable
- **Mutable objects** can be changed after creation: lists, dictionaries, sets
- **Immutable objects** cannot be changed: strings, tuples, integers, floats

When you "modify" an immutable object, Python creates a new object.

## Pass by Reference or Value?
Python uses "pass by object reference" (also called "pass by assignment"). Mutable objects can be modified inside functions, while immutable objects cannot.

## What is self?
`self` represents the instance of a class. It allows access to the attributes and methods of the class. It must be the first parameter of instance methods (though you can name it differently, `self` is the convention).

## What is None?
`None` is Python's null value. It represents the absence of a value. Functions without a return statement return `None`. Use `is None` to check for None, not `== None`.

## Global vs Local Variables
- **Local variables** are defined inside functions and only accessible within that function
- **Global variables** are defined outside functions and accessible everywhere
- Use `global` keyword to modify a global variable inside a function

## What is PEP 8?
PEP 8 is the style guide for Python code. Key rules:
- Use 4 spaces for indentation
- Limit lines to 79 characters
- Use snake_case for functions and variables
- Use CamelCase for classes
- Use UPPER_CASE for constants

## What is __init__.py?
`__init__.py` makes a directory a Python package. It can be empty or contain initialization code for the package. In Python 3.3+, it's optional for namespace packages.

## What is pip?
pip is the package installer for Python. It installs packages from PyPI (Python Package Index).
- Install: `pip install package_name`
- Uninstall: `pip uninstall package_name`
- List installed: `pip list`
- Save dependencies: `pip freeze > requirements.txt`
