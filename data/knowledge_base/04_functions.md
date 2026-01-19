# Python Functions

Functions are reusable blocks of code that perform specific tasks. They help organize code, improve readability, and promote code reuse.

## Defining Functions

Use the `def` keyword to define a function:
```python
def greet(name):
    return f"Hello, {name}!"
```

## Function Parameters

### Positional Parameters
Parameters that must be provided in the correct order.

### Default Parameters
Parameters with default values that are optional:
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
```

### Keyword Arguments
Arguments passed by name, allowing any order:
```python
greet(greeting="Hi", name="Alice")
```

### *args and **kwargs
- `*args`: Accept variable number of positional arguments as a tuple
- `**kwargs`: Accept variable number of keyword arguments as a dictionary

```python
def flexible(*args, **kwargs):
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")
```

## Return Values

Functions return values using the `return` statement. Functions without an explicit return statement return `None`. Multiple values can be returned as a tuple.

## Lambda Functions

Anonymous functions defined in a single line:
```python
square = lambda x: x ** 2
add = lambda a, b: a + b
```

## Docstrings

Document functions using docstrings:
```python
def calculate_area(radius):
    """
    Calculate the area of a circle.
    
    Args:
        radius: The radius of the circle.
        
    Returns:
        The area of the circle.
    """
    return 3.14159 * radius ** 2
```

## Best Practices
- Use descriptive function names
- Keep functions focused on a single task
- Document functions with docstrings
- Use type hints for better code clarity
