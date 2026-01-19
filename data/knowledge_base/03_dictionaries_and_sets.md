# Python Dictionaries and Sets

Dictionaries and sets are fundamental data structures in Python for storing and organizing data efficiently.

## Dictionaries

Dictionaries are unordered collections of key-value pairs. They provide fast lookup, insertion, and deletion operations.

### Creating Dictionaries
```python
empty_dict = {}
person = {"name": "Alice", "age": 30, "city": "New York"}
dict_constructor = dict(name="Bob", age=25)
```

### Dictionary Operations
- **Access**: `dict[key]` or `dict.get(key, default)`
- **Add/Update**: `dict[key] = value`
- **Delete**: `del dict[key]` or `dict.pop(key)`
- **Keys**: `dict.keys()` returns all keys
- **Values**: `dict.values()` returns all values
- **Items**: `dict.items()` returns key-value pairs

### Dictionary Comprehension
Create dictionaries using comprehension syntax:
```python
squares = {x: x**2 for x in range(5)}
```

## Sets

Sets are unordered collections of unique elements. They are useful for membership testing and eliminating duplicates.

### Creating Sets
```python
empty_set = set()  # Note: {} creates an empty dict
numbers = {1, 2, 3, 4, 5}
from_list = set([1, 2, 2, 3])  # Duplicates removed
```

### Set Operations
- **Add**: `set.add(element)`
- **Remove**: `set.remove(element)` or `set.discard(element)`
- **Union**: `set1 | set2` or `set1.union(set2)`
- **Intersection**: `set1 & set2` or `set1.intersection(set2)`
- **Difference**: `set1 - set2` or `set1.difference(set2)`
- **Symmetric Difference**: `set1 ^ set2`

### Frozen Sets
Frozen sets are immutable versions of sets. They can be used as dictionary keys or elements of other sets.
