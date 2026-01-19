# Python Control Flow

## Conditional Statements

### if, elif, else
Execute code based on conditions:
```python
x = 10
if x > 0:
    print("Positive")
elif x < 0:
    print("Negative")
else:
    print("Zero")
```

### Ternary Operator
Shorthand for simple if-else:
```python
result = "even" if x % 2 == 0 else "odd"
```

## Loops

### for loop
Iterate over a sequence:
```python
for item in [1, 2, 3]:
    print(item)

for i in range(5):
    print(i)

for key, value in dict.items():
    print(key, value)
```

### while loop
Execute while condition is true:
```python
count = 0
while count < 5:
    print(count)
    count += 1
```

### break
Exit the loop immediately:
```python
for i in range(10):
    if i == 5:
        break
    print(i)  # prints 0-4
```

### continue
Skip to next iteration:
```python
for i in range(5):
    if i == 2:
        continue
    print(i)  # prints 0, 1, 3, 4
```

### pass
Do nothing (placeholder):
```python
if condition:
    pass  # TODO: implement later
```

### else with loops
Execute when loop completes without break:
```python
for i in range(5):
    if i == 10:
        break
else:
    print("Loop completed")  # This prints
```

## Match Statement (Python 3.10+)

Pattern matching similar to switch/case:
```python
match status:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
    case _:
        print("Unknown")
```

## Boolean Operators

- `and`: True if both are True
- `or`: True if at least one is True  
- `not`: Inverts the boolean value

```python
if x > 0 and x < 10:
    print("Single digit positive")
```

## Comparison Operators

- `==` equal to
- `!=` not equal to
- `>` greater than
- `<` less than
- `>=` greater than or equal
- `<=` less than or equal
- `is` same object (identity)
- `is not` different objects
- `in` membership test
- `not in` non-membership test
