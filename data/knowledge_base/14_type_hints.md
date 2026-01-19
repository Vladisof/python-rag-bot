# Python Type Hints

Type hints (annotations) allow you to specify expected types for variables, function parameters, and return values.

## Basic Type Hints

```python
# Variable annotations
name: str = "Alice"
age: int = 30
price: float = 19.99
is_active: bool = True
```

## Function Type Hints

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"

def add(a: int, b: int) -> int:
    return a + b

def process() -> None:
    print("Processing...")
```

## Collection Types

```python
from typing import List, Dict, Set, Tuple

numbers: List[int] = [1, 2, 3]
scores: Dict[str, int] = {"Alice": 100}
unique: Set[str] = {"a", "b", "c"}
point: Tuple[int, int] = (10, 20)
```

Python 3.9+ allows built-in types directly:
```python
numbers: list[int] = [1, 2, 3]
scores: dict[str, int] = {"Alice": 100}
```

## Optional and Union Types

```python
from typing import Optional, Union

# Optional means the value can be None
def find_user(id: int) -> Optional[str]:
    return None

# Union means one of multiple types
def process(value: Union[int, str]) -> str:
    return str(value)

# Python 3.10+ syntax
def process(value: int | str) -> str:
    return str(value)
```

## Any and Callable

```python
from typing import Any, Callable

def process_any(value: Any) -> Any:
    return value

def apply(func: Callable[[int, int], int], a: int, b: int) -> int:
    return func(a, b)
```

## Type Aliases

```python
from typing import List, Tuple

# Create type aliases for complex types
Vector = List[float]
Point = Tuple[float, float]

def distance(p1: Point, p2: Point) -> float:
    pass
```

## Generic Types

```python
from typing import TypeVar, Generic

T = TypeVar('T')

class Box(Generic[T]):
    def __init__(self, item: T):
        self.item = item
    
    def get(self) -> T:
        return self.item
```

## Benefits of Type Hints

1. **Better IDE Support**: Autocomplete and error detection
2. **Documentation**: Self-documenting code
3. **Bug Prevention**: Catch type errors early
4. **Static Analysis**: Tools like mypy can check types

Note: Type hints are not enforced at runtime by default.
