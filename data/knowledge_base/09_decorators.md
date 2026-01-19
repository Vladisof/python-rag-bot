# Python Decorators

Decorators let you modify or extend function behavior without changing the function itself. They're functions that take a function and return a modified version.

## How They Work

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before call")
        result = func(*args, **kwargs)
        print("After call")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")
```

The `@decorator` syntax is just shorthand for `func = decorator(func)`.

## Decorators with Arguments

Create decorators that accept arguments:
```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")
```

## Preserving Function Metadata

Use `functools.wraps` to preserve the original function's metadata:
```python
from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

## Common Use Cases

### Timing Functions
```python
import time

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper
```

### Logging
```python
def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}, {kwargs}")
        return func(*args, **kwargs)
    return wrapper
```

### Authentication
Decorators are commonly used in web frameworks to check user authentication before allowing access to certain views or endpoints.

## Class Decorators

Decorators can also be applied to classes to modify class behavior or add functionality to all instances.

## Built-in Decorators

- `@property`: Create getter/setter properties
- `@staticmethod`: Define static methods
- `@classmethod`: Define class methods
- `@abstractmethod`: Define abstract methods (ABC)
