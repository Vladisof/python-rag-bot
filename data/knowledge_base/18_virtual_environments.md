# Python Virtual Environments

Virtual environments isolate project dependencies, preventing conflicts between different projects.

## Why Use Virtual Environments?

1. **Dependency Isolation**: Each project has its own packages
2. **Version Control**: Different projects can use different package versions
3. **Clean Development**: No global package pollution
4. **Reproducibility**: Easy to replicate environments

## Creating Virtual Environments

### Using venv (Built-in)
```bash
# Create virtual environment
python -m venv myenv

# Windows activation
myenv\Scripts\activate

# Unix/macOS activation
source myenv/bin/activate

# Deactivate
deactivate
```

### Using virtualenv
```bash
pip install virtualenv
virtualenv myenv
```

## Managing Dependencies

### Installing Packages
```bash
pip install package_name
pip install package_name==1.2.3  # Specific version
pip install package_name>=1.0    # Minimum version
```

### requirements.txt
Create a requirements file:
```bash
pip freeze > requirements.txt
```

Install from requirements:
```bash
pip install -r requirements.txt
```

### Example requirements.txt
```
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic>=2.0,<3.0
requests~=2.31.0
```

## Version Specifiers

- `==`: Exact version
- `>=`: Minimum version
- `<=`: Maximum version
- `~=`: Compatible release
- `!=`: Exclude version

## Virtual Environment Best Practices

1. **One environment per project**: Don't share environments
2. **Don't commit venv**: Add to .gitignore
3. **Use requirements.txt**: Document dependencies
4. **Regular updates**: Keep packages up to date
5. **Development dependencies**: Separate from production

## Alternative Tools

### pipenv
Combines pip and virtualenv:
```bash
pip install pipenv
pipenv install requests
pipenv shell
```

### poetry
Modern dependency management:
```bash
pip install poetry
poetry init
poetry add requests
poetry shell
```

### conda
For data science environments:
```bash
conda create -n myenv python=3.10
conda activate myenv
conda install numpy pandas
```
