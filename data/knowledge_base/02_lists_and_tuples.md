# Python Lists and Tuples

Lists and tuples are sequence data types in Python used to store collections of items.

## Lists

Lists are ordered, mutable collections that can contain elements of different types. They are defined using square brackets [].

### Creating Lists
```python
empty_list = []
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
nested = [[1, 2], [3, 4]]
```

### List Operations
- **Append**: Add an element to the end with `list.append(item)`
- **Insert**: Insert at specific position with `list.insert(index, item)`
- **Remove**: Remove first occurrence with `list.remove(item)`
- **Pop**: Remove and return item at index with `list.pop(index)`
- **Extend**: Add multiple items with `list.extend(iterable)`

### List Slicing
Access portions of a list using slicing: `list[start:stop:step]`
- Negative indices count from the end
- Omitting start defaults to 0
- Omitting stop defaults to the end

## Tuples

Tuples are ordered, immutable collections. They are defined using parentheses () or just commas.

### Creating Tuples
```python
empty_tuple = ()
single = (1,)  # Note the comma
coordinates = (10, 20)
mixed_tuple = (1, "hello", 3.14)
```

### Tuple Characteristics
- Immutable: Cannot be changed after creation
- Faster than lists for iteration
- Can be used as dictionary keys
- Support unpacking: `x, y = (10, 20)`

### When to Use Each
Use lists when you need a mutable collection. Use tuples when data should not change, for dictionary keys, or for function returns with multiple values.
