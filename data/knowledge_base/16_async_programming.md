# Python Async Programming

Asynchronous programming allows concurrent execution of tasks, improving performance for I/O-bound operations.

## async and await Keywords

```python
import asyncio

async def fetch_data():
    print("Fetching...")
    await asyncio.sleep(1)  # Non-blocking sleep
    return "Data received"

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())
```

## Coroutines

Functions defined with `async def` are coroutines. They must be awaited or scheduled for execution.

```python
async def greet(name):
    return f"Hello, {name}!"

# Must await to get result
async def main():
    message = await greet("Alice")
    print(message)
```

## Running Multiple Tasks

### asyncio.gather()
Run multiple coroutines concurrently:
```python
async def main():
    results = await asyncio.gather(
        fetch_data("url1"),
        fetch_data("url2"),
        fetch_data("url3")
    )
```

### asyncio.create_task()
Create task for concurrent execution:
```python
async def main():
    task1 = asyncio.create_task(fetch_data("url1"))
    task2 = asyncio.create_task(fetch_data("url2"))
    
    result1 = await task1
    result2 = await task2
```

## Async Context Managers

```python
class AsyncResource:
    async def __aenter__(self):
        await self.connect()
        return self
    
    async def __aexit__(self, *args):
        await self.disconnect()

async with AsyncResource() as resource:
    await resource.do_something()
```

## Async Iterators

```python
class AsyncCounter:
    def __init__(self, max_count):
        self.max = max_count
        self.count = 0
    
    def __aiter__(self):
        return self
    
    async def __anext__(self):
        if self.count >= self.max:
            raise StopAsyncIteration
        self.count += 1
        await asyncio.sleep(0.1)
        return self.count

async for num in AsyncCounter(5):
    print(num)
```

## When to Use Async

**Good for:**
- Network requests (HTTP, database)
- File I/O operations
- Concurrent API calls
- Web servers and frameworks

**Not suitable for:**
- CPU-bound tasks (use multiprocessing)
- Simple sequential operations

## Common Libraries

- `aiohttp`: Async HTTP client/server
- `asyncpg`: Async PostgreSQL
- `aiofiles`: Async file operations
- `FastAPI`: Async web framework
