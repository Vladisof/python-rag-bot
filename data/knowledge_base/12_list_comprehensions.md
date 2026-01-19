# Python List Comprehensions

List comprehensions provide a concise way to create lists based on existing iterables.

## Basic Syntax

```python
[expression for item in iterable]
```

### Examples
```python
# Squares of numbers 0-9
squares = [x**2 for x in range(10)]

# Convert to uppercase
words = ["hello", "world"]
upper_words = [w.upper() for w in words]
```

## Conditional List Comprehensions

### Filtering with if
```python
# Even numbers only
evens = [x for x in range(10) if x % 2 == 0]
```

### if-else Expression
```python
# Label as even or odd
labels = ["even" if x % 2 == 0 else "odd" for x in range(10)]
```

## Nested List Comprehensions

### Flatten a 2D List
```python
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [num for row in matrix for num in row]
```

### Create a 2D List
```python
matrix = [[j for j in range(3)] for i in range(3)]
```

## Dictionary Comprehensions

```python
# Create dictionary from two lists
keys = ["a", "b", "c"]
values = [1, 2, 3]
d = {k: v for k, v in zip(keys, values)}

# Filter dictionary
original = {"a": 1, "b": 2, "c": 3}
filtered = {k: v for k, v in original.items() if v > 1}
```

## Set Comprehensions

```python
# Unique squares
unique_squares = {x**2 for x in [-2, -1, 0, 1, 2]}
# Result: {0, 1, 4}
```

## When to Use Comprehensions

**Use comprehensions when:**
- Transforming or filtering data
- Creating new collections from existing ones
- Logic is simple and readable

**Avoid comprehensions when:**
- Logic is complex
- Side effects are needed
- Readability suffers

## Performance

List comprehensions are generally faster than equivalent for loops because they're optimized at the bytecode level. However, for very large datasets, consider generators instead.
