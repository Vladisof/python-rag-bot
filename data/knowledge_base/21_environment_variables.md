# Python Environment Variables

Environment variables are used to configure applications without hardcoding sensitive information.

## Accessing Environment Variables

```python
import os

# Get environment variable
api_key = os.environ.get("API_KEY")
api_key = os.getenv("API_KEY")  # Same as above

# Get with default value
debug = os.getenv("DEBUG", "False")

# Get required variable (raises KeyError if missing)
api_key = os.environ["API_KEY"]
```

## Setting Environment Variables

### In Python
```python
import os

os.environ["MY_VAR"] = "value"
```

### In Terminal (Windows)
```cmd
set MY_VAR=value
```

### In Terminal (Unix/Mac)
```bash
export MY_VAR=value
```

## Using .env Files

The `python-dotenv` library loads variables from .env files:

### .env File
```
DATABASE_URL=postgresql://localhost/mydb
SECRET_KEY=your-secret-key
DEBUG=True
```

### Loading .env
```python
from dotenv import load_dotenv
import os

load_dotenv()  # Load from .env file

database_url = os.getenv("DATABASE_URL")
secret_key = os.getenv("SECRET_KEY")
debug = os.getenv("DEBUG", "False").lower() == "true"
```

## Pydantic Settings

Use pydantic for validated configuration:
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    secret_key: str
    debug: bool = False
    
    class Config:
        env_file = ".env"

settings = Settings()
print(settings.database_url)
```

## Best Practices

1. **Never commit secrets**: Add .env to .gitignore
2. **Provide examples**: Create .env.example with dummy values
3. **Use defaults wisely**: Provide safe defaults
4. **Validate early**: Check required variables at startup
5. **Type conversion**: Convert strings to appropriate types
6. **Document variables**: List all required variables in README

## Common Environment Variables

- `DATABASE_URL`: Database connection string
- `SECRET_KEY`: Application secret for encryption
- `DEBUG`: Enable/disable debug mode
- `API_KEY`: External API credentials
- `PORT`: Server port
- `HOST`: Server host
- `LOG_LEVEL`: Logging verbosity

## Security Considerations

- Never log environment variables
- Use different values for development and production
- Rotate secrets regularly
- Use secret management services in production
- Restrict access to .env files
