# Python Data Structures and Operations

## List Methods

```python
# Adding elements
lst.append(x)      # Add to end
lst.insert(i, x)   # Insert at index
lst.extend([1,2])  # Add multiple items

# Removing elements
lst.remove(x)      # Remove first occurrence
lst.pop()          # Remove and return last
lst.pop(i)         # Remove at index
lst.clear()        # Remove all

# Finding elements
lst.index(x)       # Find index of x
lst.count(x)       # Count occurrences
x in lst           # Check membership

# Sorting
lst.sort()              # Sort in place
lst.sort(reverse=True)  # Sort descending
lst.reverse()           # Reverse in place
sorted(lst)             # Return new sorted list

# Copying
lst.copy()         # Shallow copy
lst[:]             # Slice copy
```

## Dictionary Methods

```python
# Creating
d = {}
d = dict()
d = {"key": "value"}

# Accessing
d["key"]           # Get value (raises KeyError)
d.get("key")       # Get value (returns None)
d.get("key", default)  # Get with default

# Modifying
d["key"] = value   # Set value
d.update({...})    # Update multiple
d.setdefault(k, v) # Set if missing

# Removing
del d["key"]       # Delete key
d.pop("key")       # Remove and return
d.popitem()        # Remove last item
d.clear()          # Remove all

# Iterating
d.keys()           # All keys
d.values()         # All values
d.items()          # Key-value pairs

# Checking
"key" in d         # Check if key exists
len(d)             # Number of items
```

## Set Methods

```python
# Creating
s = set()
s = {1, 2, 3}

# Adding/Removing
s.add(x)           # Add element
s.remove(x)        # Remove (raises KeyError)
s.discard(x)       # Remove (no error)
s.pop()            # Remove arbitrary
s.clear()          # Remove all

# Set Operations
a | b              # Union
a & b              # Intersection
a - b              # Difference
a ^ b              # Symmetric difference
a.union(b)
a.intersection(b)
a.difference(b)

# Checking
x in s             # Membership
a.issubset(b)      # Is a subset
a.issuperset(b)    # Is a superset
```

## String Methods

```python
# Case
s.upper()          # UPPERCASE
s.lower()          # lowercase
s.title()          # Title Case
s.capitalize()     # First letter cap
s.swapcase()       # sWAP cASE

# Searching
s.find("x")        # Index or -1
s.index("x")       # Index or error
s.count("x")       # Count occurrences
s.startswith("x")  # Check start
s.endswith("x")    # Check end

# Modifying
s.strip()          # Remove whitespace
s.lstrip()         # Remove left
s.rstrip()         # Remove right
s.replace(old,new) # Replace all

# Splitting/Joining
s.split()          # Split by whitespace
s.split(",")       # Split by delimiter
",".join(list)     # Join with delimiter
s.splitlines()     # Split by newlines

# Checking
s.isalpha()        # Only letters
s.isdigit()        # Only digits
s.isalnum()        # Letters or digits
s.isspace()        # Only whitespace
```

## Slicing

Works on lists, strings, tuples:
```python
s[start:stop:step]
s[1:4]      # Elements 1, 2, 3
s[:3]       # First 3 elements
s[2:]       # From index 2 to end
s[-1]       # Last element
s[-3:]      # Last 3 elements
s[::2]      # Every second element
s[::-1]     # Reversed
```
