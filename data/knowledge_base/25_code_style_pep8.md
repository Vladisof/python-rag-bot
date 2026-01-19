# Python Code Style and PEP 8

PEP 8 is the official style guide for Python code, promoting readable and consistent code.

## Naming Conventions

### Variables and Functions
Use lowercase with underscores (snake_case):
```python
user_name = "Alice"
def calculate_total():
    pass
```

### Classes
Use CamelCase (PascalCase):
```python
class UserAccount:
    pass

class HTTPConnection:
    pass
```

### Constants
Use uppercase with underscores:
```python
MAX_SIZE = 100
PI = 3.14159
DATABASE_URL = "localhost"
```

### Private Members
Use single underscore prefix for internal use:
```python
_internal_variable = 42
def _helper_function():
    pass
```

Use double underscore for name mangling:
```python
class MyClass:
    def __init__(self):
        self.__private_attr = "hidden"
```

## Indentation and Spacing

- Use 4 spaces per indentation level
- Never mix tabs and spaces
- Limit lines to 79 characters (or 99 for modern projects)
- Use blank lines to separate functions and classes

## Imports

```python
# Standard library imports
import os
import sys

# Third-party imports
import requests
import pandas as pd

# Local imports
from mypackage import mymodule
```

### Import Guidelines
- One import per line for standard imports
- Group imports in order: standard library, third-party, local
- Use absolute imports when possible
- Avoid wildcard imports (`from module import *`)

## Whitespace

```python
# Good
spam(ham[1], {eggs: 2})
x = 1
y = 2
func(arg1, arg2)

# Bad
spam( ham[ 1 ], { eggs: 2 } )
x=1
y=2
func(arg1,arg2)
```

## Comments

```python
# Inline comments should be separated by two spaces
x = x + 1  # Increment x

# Block comments describe the following code
# They can span multiple lines
# Each line starts with # and a space

def complex_function():
    """
    Docstrings describe what a function does.
    
    Args:
        None
    
    Returns:
        None
    """
    pass
```

## Tools for Style Checking

- **flake8**: Style checker
- **black**: Auto-formatter
- **isort**: Import sorter
- **pylint**: Code analyzer
- **mypy**: Type checker

## Running Style Checkers

```bash
pip install flake8 black isort
flake8 mycode.py
black mycode.py
isort mycode.py
```
