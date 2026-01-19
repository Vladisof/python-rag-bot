# Python Logging

The logging module provides a flexible framework for generating log messages from Python programs.

## Basic Logging

```python
import logging

logging.debug("Debug message")
logging.info("Info message")
logging.warning("Warning message")
logging.error("Error message")
logging.critical("Critical message")
```

## Logging Levels

From lowest to highest severity:
1. **DEBUG** (10): Detailed diagnostic information
2. **INFO** (20): Confirmation that things are working
3. **WARNING** (30): Something unexpected happened
4. **ERROR** (40): Serious problem, some function failed
5. **CRITICAL** (50): Program may not be able to continue

## Basic Configuration

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='app.log',
    filemode='w'
)
```

## Format Specifiers

- `%(asctime)s`: Human-readable time
- `%(name)s`: Logger name
- `%(levelname)s`: Log level
- `%(message)s`: Log message
- `%(filename)s`: Source file name
- `%(lineno)d`: Line number
- `%(funcName)s`: Function name

## Creating Loggers

```python
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Create handler
handler = logging.FileHandler('app.log')
handler.setLevel(logging.INFO)

# Create formatter
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)

# Add handler to logger
logger.addHandler(handler)

logger.info("Application started")
```

## Multiple Handlers

```python
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.WARNING)

# File handler
file_handler = logging.FileHandler('debug.log')
file_handler.setLevel(logging.DEBUG)

logger.addHandler(console_handler)
logger.addHandler(file_handler)
```

## Logging Exceptions

```python
try:
    result = 1 / 0
except ZeroDivisionError:
    logger.exception("Division error occurred")
    # Automatically includes traceback
```

## Best Practices

1. Use `__name__` for logger names
2. Configure logging at application startup
3. Use appropriate log levels
4. Don't use print() for logging
5. Include relevant context in messages
6. Use structured logging for complex applications
7. Rotate log files to manage disk space

## Logging Configuration from File

```python
import logging.config

logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
```
