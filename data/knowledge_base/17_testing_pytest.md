# Python Testing with pytest

pytest is the most popular testing framework for Python, offering simple syntax and powerful features.

## Basic Test Structure

```python
# test_calculator.py
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
    
def test_add_negative():
    assert add(-1, 1) == 0
```

## Running Tests

```bash
pytest                    # Run all tests
pytest test_file.py       # Run specific file
pytest -v                 # Verbose output
pytest -k "test_add"      # Run tests matching pattern
pytest --tb=short         # Shorter traceback
```

## Assertions

pytest uses Python's built-in `assert` statement:
```python
def test_assertions():
    assert 1 == 1
    assert "hello" in "hello world"
    assert [1, 2, 3] == [1, 2, 3]
    assert len([1, 2, 3]) == 3
```

## Fixtures

Fixtures provide reusable test setup:
```python
import pytest

@pytest.fixture
def sample_data():
    return {"name": "Alice", "age": 30}

def test_with_fixture(sample_data):
    assert sample_data["name"] == "Alice"
```

### Fixture Scopes
- `function`: Default, runs for each test
- `class`: Runs once per class
- `module`: Runs once per module
- `session`: Runs once per test session

## Parametrized Tests

Test multiple inputs with one test function:
```python
@pytest.mark.parametrize("input,expected", [
    (2, 4),
    (3, 9),
    (4, 16),
])
def test_square(input, expected):
    assert input ** 2 == expected
```

## Testing Exceptions

```python
def test_raises_exception():
    with pytest.raises(ValueError):
        int("not a number")
    
    with pytest.raises(ValueError, match="invalid literal"):
        int("not a number")
```

## Markers

```python
@pytest.mark.skip(reason="Not implemented yet")
def test_feature():
    pass

@pytest.mark.skipif(sys.version_info < (3, 10), reason="Requires Python 3.10+")
def test_new_feature():
    pass

@pytest.mark.xfail
def test_expected_failure():
    assert False
```

## Mocking

```python
from unittest.mock import Mock, patch

def test_with_mock():
    mock_api = Mock()
    mock_api.get_data.return_value = {"status": "ok"}
    
    result = mock_api.get_data()
    assert result["status"] == "ok"
    mock_api.get_data.assert_called_once()
```

## Best Practices

1. Name test files with `test_` prefix
2. Name test functions with `test_` prefix
3. One assertion per test when possible
4. Use fixtures for common setup
5. Keep tests independent
