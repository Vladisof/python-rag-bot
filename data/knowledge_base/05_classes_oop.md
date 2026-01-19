# Python Classes and Object-Oriented Programming

Object-Oriented Programming (OOP) is a programming paradigm that organizes code into objects containing data and methods.

## Defining Classes

Classes are blueprints for creating objects:
```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} says woof!"
```

## The __init__ Method

The `__init__` method is the constructor that initializes new objects. It's called automatically when creating an instance. The `self` parameter refers to the instance being created.

## Instance vs Class Attributes

- **Instance attributes**: Unique to each object, defined in `__init__`
- **Class attributes**: Shared by all instances, defined at class level

```python
class Dog:
    species = "Canis familiaris"  # Class attribute
    
    def __init__(self, name):
        self.name = name  # Instance attribute
```

## Inheritance

Classes can inherit from other classes to reuse and extend functionality:
```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def bark(self):
        return "Woof!"
```

Use `super()` to call parent class methods.

## Encapsulation

Control access to attributes:
- **Public**: Normal attributes (accessible everywhere)
- **Protected**: Single underscore prefix `_attr` (convention only)
- **Private**: Double underscore prefix `__attr` (name mangling)

## Polymorphism

Different classes can have methods with the same name that behave differently. This allows for flexible and reusable code.

## Special Methods

Python classes can define special methods (dunder methods):
- `__str__`: String representation
- `__repr__`: Developer representation
- `__len__`: Length
- `__eq__`: Equality comparison
- `__lt__`, `__gt__`: Comparison operators
