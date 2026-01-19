# Python Walrus Operator

The walrus operator `:=` (assignment expression), introduced in Python 3.8, allows you to assign values to variables as part of an expression.

## Basic Syntax

```python
# Traditional way
n = len(data)
if n > 10:
    print(f"List too long ({n} elements)")

# With walrus operator
if (n := len(data)) > 10:
    print(f"List too long ({n} elements)")
```

## Common Use Cases

### While Loops with Input

```python
# Traditional
line = input("Enter text: ")
while line != "quit":
    print(f"You entered: {line}")
    line = input("Enter text: ")

# With walrus operator
while (line := input("Enter text: ")) != "quit":
    print(f"You entered: {line}")
```

### List Comprehensions with Filtering

```python
# Avoid computing expensive function twice
results = [y for x in data if (y := expensive_function(x)) > threshold]
```

### File Reading

```python
# Traditional
while True:
    chunk = file.read(8192)
    if not chunk:
        break
    process(chunk)

# With walrus operator
while (chunk := file.read(8192)):
    process(chunk)
```

### Regular Expression Matching

```python
import re

# Traditional
match = re.search(pattern, text)
if match:
    print(match.group())

# With walrus operator
if (match := re.search(pattern, text)):
    print(match.group())
```

## Important Notes

1. **Parentheses Required**: In many contexts, the assignment expression needs parentheses
2. **Scope**: Variable is available in the enclosing scope
3. **Not for All Cases**: Don't overuse; readability matters

## When to Use

**Good use cases:**
- Avoiding redundant function calls
- Simplifying while loops
- Conditional expressions that need the value

**Avoid when:**
- It reduces code readability
- Simple assignment is sufficient
- The expression becomes too complex

## Comparison with Regular Assignment

```python
# Regular assignment (statement)
x = 10  # This is a statement, not an expression

# Walrus operator (expression)
if (x := 10) > 5:  # This is an expression
    print(x)
```

The key difference is that `:=` is an expression that returns the assigned value, while `=` is a statement that doesn't return anything.
