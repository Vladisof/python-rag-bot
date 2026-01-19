# Python Modules and Packages

Modules and packages help organize code into reusable components.

## Modules

A module is a Python file containing definitions and statements. Any .py file is a module.

### Importing Modules

```python
import math
print(math.sqrt(16))

from math import sqrt, pi
print(sqrt(16))

from math import *  # Import all (not recommended)

import math as m  # Alias
print(m.sqrt(16))
```

### Creating Modules

Create a file `mymodule.py`:
```python
def greet(name):
    return f"Hello, {name}!"

PI = 3.14159
```

Then import it:
```python
import mymodule
print(mymodule.greet("Alice"))
```

## Packages

A package is a directory containing modules and a special `__init__.py` file.

### Package Structure
```
mypackage/
    __init__.py
    module1.py
    module2.py
    subpackage/
        __init__.py
        module3.py
```

### Importing from Packages
```python
from mypackage import module1
from mypackage.subpackage import module3
```

## The __name__ Variable

The `__name__` variable is set to `"__main__"` when a script is run directly, or to the module name when imported.

```python
if __name__ == "__main__":
    # Code here runs only when script is executed directly
    main()
```

## Standard Library Modules

Python includes many useful built-in modules:
- **os**: Operating system interface
- **sys**: System-specific parameters
- **datetime**: Date and time handling
- **json**: JSON encoding/decoding
- **re**: Regular expressions
- **collections**: Specialized container types
- **itertools**: Iterator utilities
- **functools**: Higher-order functions
- **pathlib**: Object-oriented filesystem paths

## Installing Third-Party Packages

Use pip to install packages:
```bash
pip install package_name
pip install -r requirements.txt
```

## Virtual Environments

Isolate project dependencies:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Unix
```
