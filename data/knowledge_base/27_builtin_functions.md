# Python Built-in Functions and Methods

## Common Built-in Functions

### len()
Returns the length (number of items) of an object like string, list, tuple, dictionary.
```python
len("hello")  # 5
len([1, 2, 3])  # 3
```

### range()
Generates a sequence of numbers. Used commonly in for loops.
```python
range(5)        # 0, 1, 2, 3, 4
range(1, 5)     # 1, 2, 3, 4
range(0, 10, 2) # 0, 2, 4, 6, 8
```

### print()
Outputs text to the console.
```python
print("Hello")
print("Value:", x, sep=", ", end="\n")
```

### input()
Reads a line of text from the user.
```python
name = input("Enter your name: ")
```

### type()
Returns the type of an object.
```python
type(42)       # <class 'int'>
type("hello")  # <class 'str'>
```

### isinstance()
Checks if an object is an instance of a class or tuple of classes.
```python
isinstance(5, int)           # True
isinstance("hi", (str, int)) # True
```

### enumerate()
Adds a counter to an iterable.
```python
for index, value in enumerate(['a', 'b', 'c']):
    print(index, value)  # 0 a, 1 b, 2 c
```

### zip()
Combines multiple iterables into tuples.
```python
names = ['Alice', 'Bob']
ages = [25, 30]
for name, age in zip(names, ages):
    print(name, age)
```

### map()
Applies a function to every item in an iterable.
```python
numbers = [1, 2, 3]
squares = list(map(lambda x: x**2, numbers))  # [1, 4, 9]
```

### filter()
Filters items based on a function that returns True/False.
```python
numbers = [1, 2, 3, 4, 5]
evens = list(filter(lambda x: x % 2 == 0, numbers))  # [2, 4]
```

### sorted()
Returns a new sorted list from an iterable.
```python
sorted([3, 1, 2])              # [1, 2, 3]
sorted([3, 1, 2], reverse=True) # [3, 2, 1]
```

### any() and all()
- `any()` returns True if any element is truthy
- `all()` returns True if all elements are truthy
```python
any([False, True, False])  # True
all([True, True, True])    # True
```

### min() and max()
Return minimum and maximum values.
```python
min(3, 1, 2)  # 1
max([3, 1, 2])  # 3
```

### sum()
Returns the sum of all items in an iterable.
```python
sum([1, 2, 3])  # 6
sum([1, 2, 3], 10)  # 16 (with start value)
```

### abs()
Returns the absolute value of a number.
```python
abs(-5)  # 5
```

### round()
Rounds a number to specified decimal places.
```python
round(3.14159, 2)  # 3.14
```
