# Python Generators and Iterators

Generators and iterators provide memory-efficient ways to work with sequences of data.

## Iterators

An iterator is an object that implements the iterator protocol with `__iter__()` and `__next__()` methods.

### Creating an Iterator
```python
class CountUp:
    def __init__(self, max_value):
        self.max = max_value
        self.current = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current >= self.max:
            raise StopIteration
        self.current += 1
        return self.current
```

### Using Iterators
```python
counter = CountUp(5)
for num in counter:
    print(num)  # Prints 1, 2, 3, 4, 5
```

## Generators

Generators are a simpler way to create iterators using functions with `yield` statements.

### Generator Functions
```python
def count_up(max_value):
    current = 1
    while current <= max_value:
        yield current
        current += 1

# Usage
for num in count_up(5):
    print(num)
```

### How Generators Work
When a generator function is called, it returns a generator object without executing the function body. Each call to `next()` executes until the next `yield` and returns the yielded value.

## Generator Expressions

Compact syntax similar to list comprehensions:
```python
squares = (x**2 for x in range(10))  # Generator expression
squares_list = [x**2 for x in range(10)]  # List comprehension
```

Generator expressions use parentheses and are memory-efficient for large datasets.

## Benefits of Generators

1. **Memory Efficiency**: Values are generated on-demand
2. **Lazy Evaluation**: Computation happens only when needed
3. **Infinite Sequences**: Can represent infinite data streams
4. **Pipeline Processing**: Chain multiple generators

## The yield from Statement

Delegate to a sub-generator:
```python
def chain(*iterables):
    for iterable in iterables:
        yield from iterable

list(chain([1, 2], [3, 4]))  # [1, 2, 3, 4]
```

## itertools Module

The `itertools` module provides powerful iterator building blocks:
- `count()`: Infinite counter
- `cycle()`: Infinite cycling
- `chain()`: Combine iterables
- `islice()`: Slice iterators
- `groupby()`: Group consecutive elements
