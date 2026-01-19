# Python Variables and Data Types

Python is dynamically typed - you don't declare variable types explicitly. The interpreter figures out types at runtime based on assigned values.

## Numeric Types

Python has three main numeric types:
- `int` - whole numbers like 42, -17, or 0
- `float` - decimal numbers like 3.14 or -0.001  
- `complex` - complex numbers with real and imaginary parts, written as 3+4j

Note: Python 3 removed the distinction between int and long integers. Integers can be arbitrarily large.

## Strings

Strings are text enclosed in quotes (single `'`, double `"`, or triple for multi-line). They're immutable - you can't change a string after creating it, only create new ones.

```python
name = "Alice"
greeting = 'Hello'
multiline = """This spans
multiple lines"""
```

## Booleans

Just two values: `True` and `False` (capitalized!). Used in conditions and comparisons.

## Naming Rules

Variable names:
- Must start with letter or underscore
- Can contain letters, digits, underscores
- Are case-sensitive (`Name` ≠ `name`)
- Follow snake_case convention: `user_name`, `total_count`
- Constants use UPPER_CASE: `MAX_SIZE`, `PI`

## Type Conversion

Convert between types with built-in functions: `int()`, `float()`, `str()`, `bool()`, `list()`, `tuple()`.
