# Python Pydantic Library

Pydantic is a data validation library that uses Python type annotations to validate and serialize data.

## Basic Models

```python
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True

# Create instance
user = User(id=1, name="Alice", email="alice@example.com")

# Access attributes
print(user.name)  # Alice
print(user.model_dump())  # {'id': 1, 'name': 'Alice', ...}
```

## Type Validation

Pydantic automatically validates and converts types:
```python
user = User(id="1", name="Alice", email="alice@example.com")
print(user.id)  # 1 (converted to int)
print(type(user.id))  # <class 'int'>

# Invalid data raises ValidationError
User(id="not a number", name="Alice", email="alice@example.com")
```

## Field Constraints

```python
from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0, description="Price must be positive")
    quantity: int = Field(ge=0, default=0)
    tags: list[str] = Field(default_factory=list)
```

## Custom Validators

```python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    name: str
    email: str
    
    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('Invalid email format')
        return v.lower()
```

## Nested Models

```python
class Address(BaseModel):
    street: str
    city: str
    country: str

class User(BaseModel):
    name: str
    address: Address

user = User(
    name="Alice",
    address={"street": "123 Main St", "city": "NYC", "country": "USA"}
)
```

## Optional Fields

```python
from typing import Optional

class User(BaseModel):
    name: str
    nickname: Optional[str] = None
    age: int | None = None  # Python 3.10+
```

## Serialization

```python
user = User(id=1, name="Alice", email="alice@example.com")

# To dictionary
user.model_dump()
user.model_dump(exclude={'email'})
user.model_dump(include={'name', 'id'})

# To JSON
user.model_dump_json()
```

## Parsing

```python
# From dictionary
user = User.model_validate({"id": 1, "name": "Alice", "email": "a@b.com"})

# From JSON
user = User.model_validate_json('{"id": 1, "name": "Alice", "email": "a@b.com"}')
```

## Configuration

```python
class User(BaseModel):
    name: str
    
    model_config = {
        "str_strip_whitespace": True,
        "validate_assignment": True,
        "extra": "forbid"
    }
```

## Common Use Cases

- API request/response validation
- Configuration management
- Data parsing and transformation
- Form validation
- Database model serialization
