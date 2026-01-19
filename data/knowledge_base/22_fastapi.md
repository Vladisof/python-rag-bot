# FastAPI Web Framework

FastAPI is a modern, high-performance web framework for building APIs with Python 3.7+.

## Basic Application

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}
```

## Running the Application

```bash
uvicorn main:app --reload
```

## Path Parameters

```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
```

## Query Parameters

```python
@app.get("/items/")
def list_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}
```

## Request Body with Pydantic

```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    is_available: bool = True

@app.post("/items/")
def create_item(item: Item):
    return item
```

## Response Models

```python
class ItemResponse(BaseModel):
    id: int
    name: str

@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    return {"id": item_id, "name": "Sample"}
```

## HTTP Status Codes

```python
from fastapi import HTTPException, status

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return items[item_id]
```

## Dependency Injection

```python
from fastapi import Depends

def get_db():
    db = Database()
    try:
        yield db
    finally:
        db.close()

@app.get("/users/")
def get_users(db: Database = Depends(get_db)):
    return db.get_users()
```

## Middleware

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Async Endpoints

```python
@app.get("/async-data")
async def get_async_data():
    data = await fetch_data()
    return data
```

## Features

- Automatic API documentation (Swagger UI at /docs)
- Data validation with Pydantic
- Async support
- Dependency injection
- Type hints for parameters
- High performance (on par with NodeJS and Go)
