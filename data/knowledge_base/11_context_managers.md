# Python Context Managers

Context managers provide a clean way to manage resources like files, locks, and database connections.

## The with Statement

Context managers are used with the `with` statement:
```python
with open("file.txt", "r") as f:
    content = f.read()
# File is automatically closed
```

## How Context Managers Work

A context manager must implement two methods:
- `__enter__()`: Called when entering the `with` block
- `__exit__()`: Called when exiting the `with` block

```python
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        return False  # Don't suppress exceptions
```

## The contextlib Module

### @contextmanager Decorator
Create context managers using generators:
```python
from contextlib import contextmanager

@contextmanager
def open_file(filename, mode):
    f = open(filename, mode)
    try:
        yield f
    finally:
        f.close()
```

### suppress
Suppress specific exceptions:
```python
from contextlib import suppress

with suppress(FileNotFoundError):
    os.remove("nonexistent.txt")
```

### redirect_stdout
Redirect standard output:
```python
from contextlib import redirect_stdout
import io

f = io.StringIO()
with redirect_stdout(f):
    print("Hello")
output = f.getvalue()
```

## Multiple Context Managers

Use multiple context managers in one `with` statement:
```python
with open("input.txt") as infile, open("output.txt", "w") as outfile:
    outfile.write(infile.read())
```

## Common Use Cases

1. **File operations**: Automatic closing
2. **Database connections**: Automatic commit/rollback
3. **Locks**: Automatic release
4. **Temporary changes**: Restore original state
5. **Timing blocks**: Measure execution time

## Best Practices

- Use context managers for resource management
- Prefer `@contextmanager` for simple cases
- Always handle exceptions in `__exit__`
- Return `False` from `__exit__` unless you want to suppress exceptions
