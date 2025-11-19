# 01 - Basic Python Concepts 🐍

## Table of Contents
- [Introduction to Python](#introduction-to-python)
- [Data Types](#data-types)
- [Variables](#variables)
- [Arithmetic Operations](#arithmetic-operations)
- [String Operations](#string-operations)
- [Input/Output](#inputoutput)
- [Type Conversion](#type-conversion)
- [Practice Exercises](#practice-exercises)

---

## Introduction to Python

**Python** is a high-level, interpreted, and general-purpose programming language known for its simplicity and readability.

### Why Python for Data Science?
- ✅ **Easy to Learn**: Simple, clean syntax
- ✅ **Powerful Libraries**: NumPy, Pandas, Scikit-learn
- ✅ **Large Community**: Extensive support and resources
- ✅ **Versatile**: Web dev, automation, AI/ML, data analysis
- ✅ **Interpreted**: No compilation needed

### Python Features
- **Interpreted Language**: Code executed line by line
- **Dynamically Typed**: No need to declare variable types
- **Object-Oriented**: Everything is an object
- **Indentation-Based**: Uses whitespace for code blocks

---

## Data Types

Python has several built-in data types. Understanding them is crucial!

### 1. Numeric Types

#### **Integer (int)**
Whole numbers without decimal points.

```python
age = 25
year = 2024
negative_num = -10
large_num = 1_000_000  # Underscores for readability

print(type(age))  # Output: <class 'int'>
```

#### **Float (float)**
Numbers with decimal points.

```python
pi = 3.14159
temperature = -5.5
scientific = 2.5e3  # 2.5 × 10³ = 2500.0

print(type(pi))  # Output: <class 'float'>
```

#### **Complex (complex)**
Numbers with real and imaginary parts.

```python
z = 3 + 4j
print(z.real)  # Output: 3.0
print(z.imag)  # Output: 4.0
```

### 2. String Type (str)

Sequences of characters enclosed in quotes.

```python
name = "Python"
greeting = 'Hello, World!'
multiline = """This is a
multiline string"""

print(type(name))  # Output: <class 'str'>
```

### 3. Boolean Type (bool)

Represents `True` or `False` values.

```python
is_student = True
has_graduated = False

print(type(is_student))  # Output: <class 'bool'>
print(5 > 3)  # Output: True
print(10 == 5)  # Output: False
```

### 4. None Type

Represents the absence of a value.

```python
result = None
print(type(result))  # Output: <class 'NoneType'>
```

---

## Variables

Variables are containers for storing data values.

### Variable Naming Rules
✅ **Valid**:
- Must start with letter or underscore: `name`, `_value`
- Can contain letters, numbers, underscores: `user_123`
- Case-sensitive: `Age` ≠ `age`

❌ **Invalid**:
- Cannot start with number: `2name`
- Cannot contain spaces: `first name`
- Cannot use reserved keywords: `class`, `if`, `for`

### Variable Assignment

```python
# Single assignment
x = 10

# Multiple assignment
a, b, c = 1, 2, 3

# Same value to multiple variables
x = y = z = 0

# Swapping values
a, b = 5, 10
a, b = b, a  # Now a=10, b=5
```

### Naming Conventions (PEP 8)

```python
# Snake case for variables and functions (recommended)
student_name = "Alice"
total_marks = 95

# Constants in uppercase
PI = 3.14159
MAX_SIZE = 100

# Class names in PascalCase (we'll learn later)
class StudentRecord:
    pass
```

---

## Arithmetic Operations

Python supports all standard mathematical operations.

### Basic Operators

```python
# Addition
result = 10 + 5  # 15

# Subtraction
result = 10 - 5  # 5

# Multiplication
result = 10 * 5  # 50

# Division (always returns float)
result = 10 / 3  # 3.3333...

# Floor Division (integer division)
result = 10 // 3  # 3

# Modulus (remainder)
result = 10 % 3  # 1

# Exponentiation (power)
result = 2 ** 3  # 8 (2³)
```

### Operator Precedence (PEMDAS)

```python
# Parentheses, Exponents, Multiplication/Division, Addition/Subtraction
result = 2 + 3 * 4  # 14 (not 20!)
result = (2 + 3) * 4  # 20

# Complex example
result = 10 + 5 * 2 ** 2 - 8 / 4
# = 10 + 5 * 4 - 2
# = 10 + 20 - 2
# = 28
```

### Augmented Assignment Operators

```python
x = 10

x += 5   # x = x + 5  → x = 15
x -= 3   # x = x - 3  → x = 12
x *= 2   # x = x * 2  → x = 24
x /= 4   # x = x / 4  → x = 6.0
x //= 2  # x = x // 2 → x = 3.0
x %= 2   # x = x % 2  → x = 1.0
x **= 3  # x = x ** 3 → x = 1.0
```

### Built-in Math Functions

```python
# Absolute value
print(abs(-10))  # 10

# Power
print(pow(2, 3))  # 8

# Round
print(round(3.14159, 2))  # 3.14

# Min and Max
print(min(1, 5, 3))  # 1
print(max(1, 5, 3))  # 5

# Sum
print(sum([1, 2, 3, 4]))  # 10
```

### Math Module (Advanced)

```python
import math

print(math.sqrt(16))      # 4.0
print(math.ceil(3.2))     # 4
print(math.floor(3.8))    # 3
print(math.pi)            # 3.14159...
print(math.factorial(5))  # 120
```

---

## String Operations

Strings are immutable sequences of characters.

### String Creation

```python
# Single quotes
name = 'Alice'

# Double quotes
message = "Hello, World!"

# Triple quotes (multiline)
paragraph = """This is line 1.
This is line 2.
This is line 3."""

# Escape characters
text = "He said, \"Python is awesome!\""
path = "C:\\Users\\Documents"
```

### String Indexing & Slicing

```python
text = "Python"

# Indexing (0-based)
print(text[0])   # 'P'
print(text[5])   # 'n'
print(text[-1])  # 'n' (last character)
print(text[-2])  # 'o' (second from last)

# Slicing [start:end:step]
print(text[0:3])    # 'Pyt'
print(text[:3])     # 'Pyt' (start from beginning)
print(text[3:])     # 'hon' (go to end)
print(text[:])      # 'Python' (entire string)
print(text[::2])    # 'Pto' (every 2nd character)
print(text[::-1])   # 'nohtyP' (reverse)
```

### String Concatenation & Repetition

```python
# Concatenation
first = "Hello"
last = "World"
full = first + " " + last  # "Hello World"

# Repetition
repeat = "Ha" * 3  # "HaHaHa"

# f-strings (Python 3.6+) - RECOMMENDED
name = "Alice"
age = 25
message = f"My name is {name} and I'm {age} years old."
print(message)  # My name is Alice and I'm 25 years old.

# format() method
message = "Name: {}, Age: {}".format(name, age)

# Old style (avoid)
message = "Name: %s, Age: %d" % (name, age)
```

### String Methods

```python
text = "  Hello, Python!  "

# Case conversion
print(text.upper())       # "  HELLO, PYTHON!  "
print(text.lower())       # "  hello, python!  "
print(text.capitalize())  # "  hello, python!  "
print(text.title())       # "  Hello, Python!  "

# Whitespace removal
print(text.strip())   # "Hello, Python!"
print(text.lstrip())  # "Hello, Python!  "
print(text.rstrip())  # "  Hello, Python!"

# Search and replace
print(text.replace("Python", "World"))  # "  Hello, World!  "
print(text.find("Python"))   # 9 (index where found)
print(text.count("l"))       # 2

# Check methods
print("hello".isalpha())   # True
print("123".isdigit())     # True
print("hello123".isalnum())  # True
print("   ".isspace())     # True

# Split and join
sentence = "Python is awesome"
words = sentence.split()  # ['Python', 'is', 'awesome']
joined = "-".join(words)  # "Python-is-awesome"

# Check start/end
print("Python".startswith("Py"))  # True
print("Python".endswith("on"))    # True
```

### String Length

```python
text = "Python"
print(len(text))  # 6
```

---

## Input/Output

### Output - print()

```python
# Basic printing
print("Hello, World!")

# Multiple values
print("Name:", "Alice", "Age:", 25)

# Separator and end parameters
print("apple", "banana", "cherry", sep=", ")  # apple, banana, cherry
print("Hello", end=" ")
print("World")  # Hello World (same line)

# Formatted output
name = "Alice"
score = 95.5
print(f"Student: {name}, Score: {score:.1f}")  # Score: 95.5
```

### Input - input()

```python
# String input (default)
name = input("Enter your name: ")
print(f"Hello, {name}!")

# Numeric input (requires conversion)
age = int(input("Enter your age: "))
height = float(input("Enter your height in meters: "))

# Multiple inputs
x, y = input("Enter two numbers: ").split()
x, y = int(x), int(y)

# Or in one line
a, b = map(int, input("Enter two numbers: ").split())
```

---

## Type Conversion

Converting between data types is essential in Python.

### Implicit Conversion (Automatic)

```python
# int + float → float
result = 10 + 5.5  # 15.5 (float)

# bool → int
result = True + 5  # 6 (True is 1)
```

### Explicit Conversion (Manual)

```python
# To integer
x = int(5.9)      # 5
x = int("100")    # 100
x = int(True)     # 1

# To float
x = float(5)      # 5.0
x = float("3.14") # 3.14

# To string
x = str(100)      # "100"
x = str(3.14)     # "3.14"

# To boolean
x = bool(1)       # True
x = bool(0)       # False
x = bool("")      # False (empty string)
x = bool("Hi")    # True (non-empty string)
```

### Checking Types

```python
x = 10
print(type(x))           # <class 'int'>
print(isinstance(x, int))  # True
```

---

## Practice Exercises

### Exercise 1: Basic Operations
```python
# Calculate the area of a rectangle
length = 10
width = 5
area = length * width
print(f"Area: {area}")

# Calculate compound interest
principal = 1000
rate = 5  # percentage
time = 2  # years
compound_interest = principal * (1 + rate/100) ** time - principal
print(f"Compound Interest: {compound_interest:.2f}")
```

### Exercise 2: String Manipulation
```python
# Reverse your name
name = input("Enter your name: ")
reversed_name = name[::-1]
print(f"Reversed: {reversed_name}")

# Count vowels
text = "Python Programming"
vowels = "aeiouAEIOU"
count = sum(1 for char in text if char in vowels)
print(f"Vowels: {count}")
```

### Exercise 3: Temperature Converter
```python
# Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")
```

### Exercise 4: Swap Two Numbers
```python
# Method 1: Using temporary variable
a, b = 10, 20
temp = a
a = b
b = temp

# Method 2: Pythonic way
a, b = 10, 20
a, b = b, a
print(f"a = {a}, b = {b}")
```

---

## Key Takeaways 🎯

1. **Python is dynamically typed** - no need to declare types
2. **Everything is an object** - even numbers and strings
3. **Use f-strings** for string formatting (modern and readable)
4. **Remember operator precedence** - use parentheses for clarity
5. **Strings are immutable** - methods return new strings
6. **Always convert input()** - it returns strings by default

---

## Common Mistakes to Avoid ❌

```python
# Mistake 1: Forgetting to convert input
age = input("Enter age: ")  # This is a string!
# age + 5  # ERROR!
age = int(input("Enter age: "))  # Correct

# Mistake 2: Integer division in Python 2 style
result = 5 / 2  # 2.5 in Python 3 (correct)
# Use // for integer division

# Mistake 3: Modifying strings
text = "Hello"
# text[0] = 'h'  # ERROR! Strings are immutable
text = 'h' + text[1:]  # Correct

# Mistake 4: Using reserved keywords
# class = "A"  # ERROR! 'class' is reserved
student_class = "A"  # Correct
```

---

## Next Steps

Now that you understand the basics, move on to **[02-Data-Structures.md](./02-Data-Structures.md)** to learn about Lists, Tuples, Sets, and Dictionaries!

---

**Happy Coding! 🚀**
