# Python Data Classes

Data classes, introduced in Python 3.7, provide a convenient way to create classes that primarily store data.

## Basic Data Class

```python
from dataclasses import dataclass

@dataclass
class Person:
    name: str
    age: int
    city: str = "Unknown"  # Default value

person = Person("Alice", 30)
print(person)  # Person(name='Alice', age=30, city='Unknown')
```

## Auto-generated Methods

The `@dataclass` decorator automatically generates:
- `__init__()`: Constructor
- `__repr__()`: String representation
- `__eq__()`: Equality comparison

## Field Options

```python
from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0
    tags: list = field(default_factory=list)  # Mutable default
    _internal: str = field(repr=False)  # Exclude from repr
```

### field() Parameters
- `default`: Default value
- `default_factory`: Factory function for mutable defaults
- `repr`: Include in __repr__ (default: True)
- `compare`: Include in comparisons (default: True)
- `hash`: Include in hash (default: None)
- `init`: Include in __init__ (default: True)

## Frozen Data Classes

Create immutable instances:
```python
@dataclass(frozen=True)
class Point:
    x: float
    y: float

point = Point(1.0, 2.0)
# point.x = 3.0  # Raises FrozenInstanceError
```

## Ordering

Enable comparison operators:
```python
@dataclass(order=True)
class Student:
    grade: float
    name: str = field(compare=False)

students = [Student(85, "Alice"), Student(90, "Bob")]
sorted_students = sorted(students)  # Sorted by grade
```

## Post-init Processing

```python
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)
    
    def __post_init__(self):
        self.area = self.width * self.height
```

## Inheritance

```python
@dataclass
class Animal:
    name: str

@dataclass
class Dog(Animal):
    breed: str
    
dog = Dog("Buddy", "Labrador")
```

## Converting to Dictionary

```python
from dataclasses import asdict, astuple

@dataclass
class Person:
    name: str
    age: int

person = Person("Alice", 30)
person_dict = asdict(person)   # {'name': 'Alice', 'age': 30}
person_tuple = astuple(person)  # ('Alice', 30)
```

## When to Use Data Classes

- Simple data containers
- Configuration objects
- API response models
- Database records
- Value objects
