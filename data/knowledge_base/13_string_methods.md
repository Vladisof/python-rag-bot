# Python String Methods

Python strings come with many built-in methods for manipulation and analysis.

## Case Conversion Methods

```python
text = "Hello World"

text.upper()      # "HELLO WORLD"
text.lower()      # "hello world"
text.title()      # "Hello World"
text.capitalize() # "Hello world"
text.swapcase()   # "hELLO wORLD"
```

## Search Methods

```python
text = "Hello World"

text.find("World")      # 6 (index or -1 if not found)
text.index("World")     # 6 (raises ValueError if not found)
text.count("l")         # 3
text.startswith("Hello") # True
text.endswith("World")   # True
"World" in text         # True
```

## Modification Methods

```python
text = "  Hello World  "

text.strip()       # "Hello World" (remove whitespace)
text.lstrip()      # "Hello World  "
text.rstrip()      # "  Hello World"
text.replace("World", "Python")  # "  Hello Python  "
```

## Split and Join

```python
# Split string into list
"a,b,c".split(",")     # ["a", "b", "c"]
"Hello World".split()  # ["Hello", "World"]

# Join list into string
",".join(["a", "b", "c"])  # "a,b,c"
" ".join(["Hello", "World"]) # "Hello World"
```

## Validation Methods

```python
"123".isdigit()      # True
"abc".isalpha()      # True
"abc123".isalnum()   # True
"   ".isspace()      # True
"Hello".istitle()    # True
"HELLO".isupper()    # True
"hello".islower()    # True
```

## Formatting Methods

```python
# String formatting
name = "Alice"
f"Hello, {name}!"              # f-string (Python 3.6+)
"Hello, {}!".format(name)      # format method
"Hello, %s!" % name            # % operator

# Alignment
"hello".center(10)    # "  hello   "
"hello".ljust(10)     # "hello     "
"hello".rjust(10)     # "     hello"
"42".zfill(5)         # "00042"
```

## Partition Methods

```python
"hello@world".partition("@")   # ("hello", "@", "world")
"hello@world@test".rpartition("@")  # ("hello@world", "@", "test")
```

## String Constants

```python
import string

string.ascii_letters  # 'abcdefghijklmnopqrstuvwxyzABCDEF...'
string.digits         # '0123456789'
string.punctuation    # '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
```
