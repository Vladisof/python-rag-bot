# Python Regular Expressions

Regular expressions (regex) are powerful patterns for matching and manipulating text.

## The re Module

```python
import re
```

## Basic Functions

### re.search()
Find first match in string:
```python
match = re.search(r'\d+', 'Order 12345')
if match:
    print(match.group())  # "12345"
```

### re.match()
Match at beginning of string:
```python
match = re.match(r'Hello', 'Hello World')
```

### re.findall()
Find all matches:
```python
numbers = re.findall(r'\d+', 'a1b2c3')  # ['1', '2', '3']
```

### re.sub()
Replace matches:
```python
result = re.sub(r'\d+', 'X', 'a1b2c3')  # 'aXbXcX'
```

### re.split()
Split by pattern:
```python
parts = re.split(r'[,;]', 'a,b;c')  # ['a', 'b', 'c']
```

## Common Patterns

### Character Classes
- `.` - Any character except newline
- `\d` - Digit [0-9]
- `\D` - Non-digit
- `\w` - Word character [a-zA-Z0-9_]
- `\W` - Non-word character
- `\s` - Whitespace
- `\S` - Non-whitespace

### Quantifiers
- `*` - Zero or more
- `+` - One or more
- `?` - Zero or one
- `{n}` - Exactly n
- `{n,m}` - Between n and m

### Anchors
- `^` - Start of string
- `$` - End of string
- `\b` - Word boundary

### Groups
- `(...)` - Capture group
- `(?:...)` - Non-capture group
- `(?P<name>...)` - Named group

## Examples

### Email Validation
```python
email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
```

### Phone Number
```python
phone_pattern = r'\(\d{3}\) \d{3}-\d{4}'
```

### Extract Data
```python
text = "Name: John, Age: 30"
match = re.search(r'Name: (\w+), Age: (\d+)', text)
name = match.group(1)  # "John"
age = match.group(2)   # "30"
```

## Flags

- `re.IGNORECASE` or `re.I` - Case insensitive
- `re.MULTILINE` or `re.M` - ^ and $ match line boundaries
- `re.DOTALL` or `re.S` - . matches newline
- `re.VERBOSE` or `re.X` - Allow comments in pattern
