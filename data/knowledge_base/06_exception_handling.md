# Python Exception Handling

Exception handling allows you to gracefully manage errors that occur during program execution.

## Try-Except Blocks

Basic exception handling structure:
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
```

## Multiple Exceptions

Handle different exception types:
```python
try:
    value = int(input("Enter a number: "))
    result = 10 / value
except ValueError:
    print("Invalid number format")
except ZeroDivisionError:
    print("Cannot divide by zero")
```

## The else and finally Clauses

- **else**: Executes if no exception occurred
- **finally**: Always executes, useful for cleanup

```python
try:
    file = open("data.txt")
except FileNotFoundError:
    print("File not found")
else:
    content = file.read()
finally:
    if 'file' in locals():
        file.close()
```

## Raising Exceptions

Raise exceptions explicitly:
```python
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age
```

## Custom Exceptions

Create custom exception classes:
```python
class ValidationError(Exception):
    def __init__(self, message, field):
        self.message = message
        self.field = field
        super().__init__(self.message)
```

## Common Built-in Exceptions

- **ValueError**: Invalid value for a type
- **TypeError**: Invalid operation for a type
- **KeyError**: Dictionary key not found
- **IndexError**: List index out of range
- **FileNotFoundError**: File does not exist
- **AttributeError**: Attribute not found
- **ImportError**: Module import failed
- **RuntimeError**: Generic runtime error

## Best Practices

- Catch specific exceptions, not bare `except:`
- Don't suppress exceptions silently
- Use exceptions for exceptional cases, not flow control
- Always clean up resources in `finally` or use context managers
