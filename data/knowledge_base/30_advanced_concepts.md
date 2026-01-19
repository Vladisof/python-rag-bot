# Python Advanced Concepts

## GIL (Global Interpreter Lock)
The GIL is a mutex that protects access to Python objects, preventing multiple native threads from executing Python bytecodes at once. This means only one thread executes Python code at a time, even on multi-core systems. For CPU-bound tasks, use multiprocessing instead of threading.

## __slots__
`__slots__` is a class variable that explicitly declares instance attributes, preventing the creation of `__dict__`. This saves memory when creating many instances.
```python
class Point:
    __slots__ = ['x', 'y']
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

## Metaclasses
A metaclass is the class of a class. Classes are instances of metaclasses. The default metaclass is `type`. Metaclasses control class creation and can modify class behavior.
```python
class MyMeta(type):
    def __new__(cls, name, bases, attrs):
        return super().__new__(cls, name, bases, attrs)
```

## Monkey Patching
Dynamically modifying a class or module at runtime. Useful for testing but can make code harder to understand.
```python
import module
module.function = new_function
```

## Descriptors
Objects that define `__get__`, `__set__`, or `__delete__` methods. Properties are implemented using descriptors.
```python
class Descriptor:
    def __get__(self, obj, type=None):
        return self._value
    def __set__(self, obj, value):
        self._value = value
```

## Magic Methods (Dunder Methods)
Special methods with double underscores:
- `__init__`: Constructor
- `__str__`: String representation for users
- `__repr__`: String representation for developers
- `__len__`: Length
- `__getitem__`: Index access
- `__setitem__`: Index assignment
- `__iter__`: Make iterable
- `__next__`: Get next item
- `__call__`: Make instance callable
- `__eq__`: Equality comparison
- `__lt__`, `__gt__`: Less/greater than
- `__add__`, `__sub__`: Math operations
- `__enter__`, `__exit__`: Context manager

## Closures
A closure is a function that remembers values from its enclosing scope even when the scope has finished executing.
```python
def outer(x):
    def inner(y):
        return x + y
    return inner
add_5 = outer(5)
add_5(3)  # 8
```

## First-Class Functions
Functions are first-class objects: they can be assigned to variables, passed as arguments, and returned from other functions.

## Duck Typing
"If it walks like a duck and quacks like a duck, it must be a duck." Python doesn't check types explicitly - it checks if an object has the required methods/attributes.

## LEGB Rule (Scope Resolution)
Python looks for variables in this order:
1. **L**ocal - inside the current function
2. **E**nclosing - in enclosing functions
3. **G**lobal - module level
4. **B**uilt-in - Python built-ins

## Copy vs Deep Copy
- `copy.copy()`: Shallow copy - copies object but references nested objects
- `copy.deepcopy()`: Deep copy - copies object and all nested objects recursively
