# Python File Handling

Python provides built-in functions and methods for reading, writing, and manipulating files.

## Opening Files

Use the `open()` function to open files:
```python
file = open("filename.txt", "r")  # Read mode
```

### File Modes
- **'r'**: Read (default)
- **'w'**: Write (creates new or truncates existing)
- **'a'**: Append (adds to end)
- **'x'**: Exclusive creation (fails if exists)
- **'b'**: Binary mode
- **'t'**: Text mode (default)
- **'+'**: Read and write

## Reading Files

### Read Entire Content
```python
content = file.read()
```

### Read Line by Line
```python
line = file.readline()
```

### Read All Lines as List
```python
lines = file.readlines()
```

### Iterate Over Lines
```python
for line in file:
    print(line.strip())
```

## Writing Files

### Write String
```python
file.write("Hello, World!")
```

### Write Multiple Lines
```python
file.writelines(["Line 1\n", "Line 2\n"])
```

## Context Managers

The recommended way to handle files using `with` statement:
```python
with open("file.txt", "r") as file:
    content = file.read()
# File automatically closed after the block
```

Context managers ensure proper resource cleanup even if exceptions occur.

## File Operations with os Module

```python
import os

os.path.exists("file.txt")  # Check if file exists
os.path.isfile("file.txt")  # Check if it's a file
os.path.isdir("folder")     # Check if it's a directory
os.remove("file.txt")       # Delete file
os.rename("old.txt", "new.txt")  # Rename file
os.listdir(".")             # List directory contents
```

## Working with JSON

```python
import json

# Write JSON
with open("data.json", "w") as f:
    json.dump({"key": "value"}, f)

# Read JSON
with open("data.json", "r") as f:
    data = json.load(f)
```
