# 04 - Functions ⚙️

## Table of Contents
- [Introduction to Functions](#introduction-to-functions)
- [Defining Functions](#defining-functions)
- [Function Parameters](#function-parameters)
- [Return Values](#return-values)
- [Lambda Functions](#lambda-functions)
- [Map, Filter, Reduce](#map-filter-reduce)
- [Generator Functions](#generator-functions)
- [Decorators](#decorators)
- [Practice Exercises](#practice-exercises)

---

## Introduction to Functions

**Functions** are reusable blocks of code that perform specific tasks.

### Why Use Functions?

✅ **Code Reusability** - Write once, use many times  
✅ **Modularity** - Break complex problems into smaller pieces  
✅ **Maintainability** - Easier to update and debug  
✅ **Abstraction** - Hide implementation details  
✅ **Testing** - Test individual components  

---

## Defining Functions

### Basic Function Syntax

```python
def function_name(parameters):
    """Docstring: describes what function does"""
    # Function body
    return value

# Example
def greet():
    """Prints a greeting message"""
    print("Hello, World!")

# Call the function
greet()  # Output: Hello, World!
```

### Function with Parameters

```python
def greet(name):
    """Greets a person by name"""
    print(f"Hello, {name}!")

greet("Alice")   # Output: Hello, Alice!
greet("Bob")     # Output: Hello, Bob!
```

### Function with Return Value

```python
def add(a, b):
    """Returns sum of two numbers"""
    return a + b

result = add(5, 3)
print(result)  # Output: 8

# Use directly in expressions
print(add(10, 20) * 2)  # Output: 60
```

### Multiple Return Values

```python
def get_stats(numbers):
    """Returns min, max, and average"""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

nums = [1, 2, 3, 4, 5]
minimum, maximum, average = get_stats(nums)
print(f"Min: {minimum}, Max: {maximum}, Avg: {average}")
```

### Docstrings

```python
def calculate_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Parameters:
        length (float): Length of rectangle
        width (float): Width of rectangle
    
    Returns:
        float: Area of rectangle
    """
    return length * width

# Access docstring
print(calculate_area.__doc__)
help(calculate_area)
```

---

## Function Parameters

### Positional Arguments

Arguments passed in order.

```python
def introduce(name, age, city):
    print(f"I'm {name}, {age} years old, from {city}")

introduce("Alice", 25, "NYC")  # Order matters!
```

### Keyword Arguments

Arguments passed by name (order doesn't matter).

```python
introduce(city="NYC", name="Alice", age=25)  # Same result
introduce(name="Bob", age=30, city="LA")
```

### Default Parameters

```python
def greet(name, greeting="Hello"):
    """Greeting has default value"""
    print(f"{greeting}, {name}!")

greet("Alice")              # Output: Hello, Alice!
greet("Bob", "Hi")          # Output: Hi, Bob!
greet("Charlie", greeting="Hey")  # Output: Hey, Charlie!
```

### Variable-Length Arguments (*args)

Accept any number of positional arguments.

```python
def sum_all(*numbers):
    """Sum any number of arguments"""
    return sum(numbers)

print(sum_all(1, 2, 3))           # 6
print(sum_all(1, 2, 3, 4, 5))     # 15
print(sum_all(10, 20, 30, 40, 50, 60))  # 210

# args is a tuple
def print_args(*args):
    print(type(args))  # <class 'tuple'>
    for arg in args:
        print(arg)

print_args(1, 2, 3, 4)
```

### Keyword Variable-Length Arguments (**kwargs)

Accept any number of keyword arguments.

```python
def print_info(**kwargs):
    """Print key-value pairs"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="NYC")
# Output:
# name: Alice
# age: 25
# city: NYC

# kwargs is a dictionary
def display_kwargs(**kwargs):
    print(type(kwargs))  # <class 'dict'>
    print(kwargs)

display_kwargs(a=1, b=2, c=3)
```

### Combining All Parameter Types

**Order matters**: positional → *args → keyword → **kwargs

```python
def complex_function(a, b, *args, key1="default", **kwargs):
    print(f"a: {a}")
    print(f"b: {b}")
    print(f"args: {args}")
    print(f"key1: {key1}")
    print(f"kwargs: {kwargs}")

complex_function(1, 2, 3, 4, 5, key1="value", x=10, y=20)
# Output:
# a: 1
# b: 2
# args: (3, 4, 5)
# key1: value
# kwargs: {'x': 10, 'y': 20}
```

### Unpacking Arguments

```python
# Unpacking list/tuple with *
def add(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
result = add(*numbers)  # Same as add(1, 2, 3)
print(result)  # 6

# Unpacking dictionary with **
def introduce(name, age, city):
    print(f"{name}, {age}, {city}")

person = {"name": "Alice", "age": 25, "city": "NYC"}
introduce(**person)  # Same as introduce(name="Alice", age=25, city="NYC")
```

---

## Return Values

### Single Return Value

```python
def square(x):
    return x ** 2

result = square(5)
print(result)  # 25
```

### Multiple Return Values (Tuple)

```python
def divide(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divide(17, 5)
print(f"Quotient: {q}, Remainder: {r}")  # Quotient: 3, Remainder: 2
```

### Return None

```python
def greet(name):
    print(f"Hello, {name}")
    # No return statement

result = greet("Alice")
print(result)  # None

# Explicit return None
def do_nothing():
    return None
```

### Early Return

```python
def check_positive(number):
    if number <= 0:
        return "Not positive"
    
    # Continue processing positive number
    return f"{number} is positive"

print(check_positive(-5))  # Not positive
print(check_positive(10))  # 10 is positive
```

### Return Different Types

```python
def safe_divide(a, b):
    if b == 0:
        return None  # Or return "Error"
    return a / b

result = safe_divide(10, 2)  # 5.0
result = safe_divide(10, 0)  # None
```

---

## Lambda Functions

**Lambda functions** are small anonymous functions (one-liners).

### Syntax

```python
# lambda arguments: expression

# Regular function
def square(x):
    return x ** 2

# Lambda equivalent
square = lambda x: x ** 2

print(square(5))  # 25
```

### Lambda with Multiple Arguments

```python
# Add two numbers
add = lambda x, y: x + y
print(add(3, 5))  # 8

# Maximum of three numbers
max_three = lambda a, b, c: max(a, b, c)
print(max_three(10, 25, 15))  # 25
```

### Lambda in Sorting

```python
# Sort list of tuples by second element
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
students.sort(key=lambda x: x[1])
print(students)  # [('Charlie', 78), ('Alice', 85), ('Bob', 92)]

# Sort dictionaries by value
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}
sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
print(sorted_scores)  # [('Bob', 92), ('Alice', 85), ('Charlie', 78)]
```

### Lambda with Conditionals

```python
# if-else in lambda
max_val = lambda a, b: a if a > b else b
print(max_val(10, 20))  # 20

# Check even/odd
is_even = lambda x: "Even" if x % 2 == 0 else "Odd"
print(is_even(5))   # Odd
print(is_even(10))  # Even
```

### When to Use Lambda vs Regular Functions

```python
# ✅ Good use of lambda (simple, one-time use)
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))

# ❌ Bad use of lambda (complex logic)
# Don't do this:
# complex = lambda x: x**2 if x > 0 else -x**2 if x < 0 else 0

# ✅ Use regular function instead
def complex_calc(x):
    if x > 0:
        return x ** 2
    elif x < 0:
        return -x ** 2
    else:
        return 0
```

---

## Map, Filter, Reduce

Functional programming tools for processing sequences.

### map()

Apply function to every element.

```python
# map(function, iterable)

# Square all numbers
numbers = [1, 2, 3, 4, 5]
squared = map(lambda x: x**2, numbers)
print(list(squared))  # [1, 4, 9, 16, 25]

# Convert to uppercase
words = ["hello", "world", "python"]
upper_words = map(str.upper, words)
print(list(upper_words))  # ['HELLO', 'WORLD', 'PYTHON']

# Multiple iterables
a = [1, 2, 3]
b = [4, 5, 6]
result = map(lambda x, y: x + y, a, b)
print(list(result))  # [5, 7, 9]

# Map vs List Comprehension
# Using map
squared = list(map(lambda x: x**2, numbers))
# Using list comprehension (more Pythonic)
squared = [x**2 for x in numbers]
```

### filter()

Filter elements based on condition.

```python
# filter(function, iterable)

# Filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = filter(lambda x: x % 2 == 0, numbers)
print(list(evens))  # [2, 4, 6, 8, 10]

# Filter positive numbers
numbers = [-5, -2, 0, 3, 7, -1, 10]
positives = filter(lambda x: x > 0, numbers)
print(list(positives))  # [3, 7, 10]

# Filter long words
words = ["hi", "hello", "world", "python", "a"]
long_words = filter(lambda w: len(w) > 3, words)
print(list(long_words))  # ['hello', 'world', 'python']

# Filter vs List Comprehension
# Using filter
evens = list(filter(lambda x: x % 2 == 0, numbers))
# Using list comprehension (more Pythonic)
evens = [x for x in numbers if x % 2 == 0]
```

### reduce()

Reduce sequence to single value.

```python
from functools import reduce

# reduce(function, iterable, initial_value)

# Sum all numbers
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda x, y: x + y, numbers)
print(total)  # 15

# Find maximum
maximum = reduce(lambda x, y: x if x > y else y, numbers)
print(maximum)  # 5

# Factorial
n = 5
factorial = reduce(lambda x, y: x * y, range(1, n + 1))
print(factorial)  # 120

# With initial value
numbers = [1, 2, 3, 4, 5]
result = reduce(lambda x, y: x + y, numbers, 10)
print(result)  # 25 (10 + 1 + 2 + 3 + 4 + 5)
```

### Combining map, filter, reduce

```python
# Find sum of squares of even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Method 1: Using map, filter, reduce
evens = filter(lambda x: x % 2 == 0, numbers)
squared = map(lambda x: x**2, evens)
result = reduce(lambda x, y: x + y, squared)
print(result)  # 220

# Method 2: Chained (more compact)
result = reduce(
    lambda x, y: x + y,
    map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers))
)

# Method 3: List comprehension (most Pythonic)
result = sum(x**2 for x in numbers if x % 2 == 0)
print(result)  # 220
```

---

## Generator Functions

**Generators** create iterators that produce values lazily (on-demand).

### Why Generators?

✅ **Memory Efficient** - Don't store all values in memory  
✅ **Lazy Evaluation** - Compute values only when needed  
✅ **Infinite Sequences** - Can represent infinite data  

### yield Keyword

```python
# Regular function (returns list)
def get_numbers(n):
    result = []
    for i in range(n):
        result.append(i)
    return result

# Generator function (yields values)
def get_numbers_gen(n):
    for i in range(n):
        yield i

# Usage
gen = get_numbers_gen(5)
print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 2

# Or iterate
for num in get_numbers_gen(5):
    print(num)  # 0, 1, 2, 3, 4
```

### Generator Examples

```python
# Fibonacci generator
def fibonacci(n):
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

for num in fibonacci(10):
    print(num, end=' ')  # 0 1 1 2 3 5 8 13 21 34

# Infinite sequence
def infinite_sequence():
    num = 0
    while True:
        yield num
        num += 1

# Use with caution!
gen = infinite_sequence()
print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 2

# Read large file line by line (memory efficient)
def read_large_file(file_path):
    with open(file_path) as file:
        for line in file:
            yield line.strip()

# Only loads one line at a time
for line in read_large_file('large_file.txt'):
    process(line)
```

### Generator Expressions

```python
# Generator expression (similar to list comprehension)
# Use () instead of []

# List comprehension (creates entire list)
squares_list = [x**2 for x in range(1000000)]  # Uses lots of memory

# Generator expression (creates values on-demand)
squares_gen = (x**2 for x in range(1000000))   # Memory efficient

# Usage
gen = (x**2 for x in range(5))
print(next(gen))  # 0
print(next(gen))  # 1

# Convert to list if needed
squares = list((x**2 for x in range(10)))
```

### Generator Methods

```python
def my_generator():
    value = 0
    while True:
        received = yield value
        if received is not None:
            value = received
        value += 1

gen = my_generator()
print(next(gen))       # 0
print(next(gen))       # 1
print(gen.send(10))    # 10
print(next(gen))       # 11
```

---

## Decorators

**Decorators** modify or enhance functions without changing their code.

### Basic Decorator

```python
# Decorator is a function that takes a function and returns a function
def my_decorator(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

# Apply decorator
@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Before function call
# Hello!
# After function call

# Without @ syntax (same result)
def say_hello():
    print("Hello!")
say_hello = my_decorator(say_hello)
```

### Decorator with Arguments

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

result = add(5, 3)
print(result)
# Output:
# Calling add
# Finished add
# 8
```

### Practical Decorators

```python
# Timing decorator
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

slow_function()  # slow_function took 1.0001 seconds

# Debug decorator
def debug(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@debug
def add(a, b):
    return a + b

add(5, 3)
# Calling add with args=(5, 3), kwargs={}
# add returned 8

# Repeat decorator
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
# Hello, Alice!
# Hello, Alice!
# Hello, Alice!
```

### Multiple Decorators

```python
@decorator1
@decorator2
def function():
    pass

# Equivalent to:
# function = decorator1(decorator2(function))
```

---

## Practice Exercises

### Exercise 1: Basic Functions
```python
# 1. Calculate factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(factorial(5))  # 120

# 2. Check if number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(17))  # True

# 3. Reverse a string
def reverse_string(s):
    return s[::-1]

print(reverse_string("hello"))  # olleh
```

### Exercise 2: Lambda Functions
```python
# 1. Sort list of tuples by name
students = [("Alice", 25), ("Bob", 20), ("Charlie", 23)]
sorted_students = sorted(students, key=lambda x: x[0])

# 2. Filter odd numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odds = list(filter(lambda x: x % 2 != 0, numbers))

# 3. Square all numbers
squared = list(map(lambda x: x**2, numbers))
```

### Exercise 3: Map, Filter, Reduce
```python
from functools import reduce

# 1. Find product of all numbers
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(product)  # 120

# 2. Get lengths of all words
words = ["hello", "world", "python"]
lengths = list(map(len, words))
print(lengths)  # [5, 5, 6]

# 3. Filter words starting with 'p'
p_words = list(filter(lambda w: w.startswith('p'), words))
print(p_words)  # ['python']
```

### Exercise 4: Generators
```python
# 1. Generate even numbers
def even_numbers(n):
    for i in range(0, n, 2):
        yield i

for num in even_numbers(10):
    print(num, end=' ')  # 0 2 4 6 8

# 2. Generate squares
def squares(n):
    for i in range(n):
        yield i ** 2

squares_gen = squares(5)
print(list(squares_gen))  # [0, 1, 4, 9, 16]
```

### Exercise 5: Real-World Functions
```python
# Temperature converter
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

print(celsius_to_fahrenheit(25))  # 77.0

# Password validator
def is_valid_password(password):
    if len(password) < 8:
        return False
    if not any(c.isupper() for c in password):
        return False
    if not any(c.islower() for c in password):
        return False
    if not any(c.isdigit() for c in password):
        return False
    return True

print(is_valid_password("Pass123"))   # False (too short)
print(is_valid_password("Password123"))  # True
```

---

## Key Takeaways 🎯

1. **Functions** promote code reuse and modularity
2. Use **default parameters** for flexibility
3. **Lambda** for simple, one-line functions
4. **map/filter** for functional transformations
5. **Generators** for memory-efficient iteration
6. **Decorators** add functionality without modifying code

---

## Common Mistakes to Avoid ❌

```python
# Mistake 1: Mutable default arguments
def bad_function(lst=[]):  # DON'T!
    lst.append(1)
    return lst

print(bad_function())  # [1]
print(bad_function())  # [1, 1] (not [1]!)

# Correct way
def good_function(lst=None):
    if lst is None:
        lst = []
    lst.append(1)
    return lst

# Mistake 2: Modifying list while iterating
def remove_evens(numbers):
    # for num in numbers:
    #     if num % 2 == 0:
    #         numbers.remove(num)  # DON'T!
    return [num for num in numbers if num % 2 != 0]

# Mistake 3: Not returning value
def add(a, b):
    result = a + b  # Forgot to return!

print(add(5, 3))  # None

# Mistake 4: Using mutable objects as default
def append_to(element, target=[]):  # DON'T!
    target.append(element)
    return target
```

---

## Next Steps

Master functions and move to **[05-Object-Oriented-Programming.md](./05-Object-Oriented-Programming.md)** to learn about classes, objects, and OOP!

---

**Happy Coding! 🚀**
