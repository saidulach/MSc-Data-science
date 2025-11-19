# 03 - Control Flow 🔀

## Table of Contents
- [Introduction to Control Flow](#introduction-to-control-flow)
- [Decision Making](#decision-making)
- [Loops](#loops)
- [Loop Control Statements](#loop-control-statements)
- [Comprehensions](#comprehensions)
- [Pattern Matching (Python 3.10+)](#pattern-matching-python-310)
- [Practice Exercises](#practice-exercises)

---

## Introduction to Control Flow

**Control flow** determines the order in which code executes. Python provides several control flow structures:
- **Conditional statements** (if/elif/else) for decision making
- **Loops** (for/while) for repetition
- **Control statements** (break/continue/pass) for loop control

---

## Decision Making

### if Statement

Execute code only if condition is True.

```python
age = 18

if age >= 18:
    print("You are an adult")
    print("You can vote")

# Output: You are an adult
#         You can vote
```

### if-else Statement

Execute one block if True, another if False.

```python
temperature = 25

if temperature > 30:
    print("It's hot outside")
else:
    print("It's comfortable")

# Output: It's comfortable
```

### if-elif-else Statement

Multiple conditions tested sequentially.

```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")  # Output: Grade: B
```

### Nested if Statements

```python
age = 25
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("You need a license")
else:
    print("You are too young to drive")
```

### Comparison Operators

```python
x = 10
y = 20

# Equal to
print(x == y)   # False

# Not equal to
print(x != y)   # True

# Greater than
print(x > y)    # False

# Less than
print(x < y)    # True

# Greater than or equal to
print(x >= 10)  # True

# Less than or equal to
print(y <= 20)  # True
```

### Logical Operators

```python
age = 25
income = 50000

# AND - both conditions must be True
if age >= 18 and income >= 30000:
    print("Loan approved")

# OR - at least one condition must be True
if age < 18 or income < 20000:
    print("Special program available")

# NOT - inverts the boolean value
is_student = False
if not is_student:
    print("Regular pricing applies")
```

### Membership Operators

```python
# in - checks if value exists in sequence
fruits = ["apple", "banana", "cherry"]
print("apple" in fruits)  # True
print("grape" in fruits)  # False

# not in
print("grape" not in fruits)  # True

# Works with strings too
text = "Python Programming"
print("Python" in text)  # True
```

### Identity Operators

```python
# is - checks if two variables refer to same object
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)     # True (same object)
print(a is c)     # False (different objects)
print(a == c)     # True (same values)

# is not
print(a is not c)  # True

# Common use with None
value = None
if value is None:
    print("Value is None")
```

### Ternary Operator (Conditional Expression)

Short-hand if-else in one line.

```python
# Syntax: value_if_true if condition else value_if_false

age = 20
status = "adult" if age >= 18 else "minor"
print(status)  # Output: adult

# Finding max
a, b = 10, 20
max_value = a if a > b else b

# Nested ternary (avoid for readability)
score = 85
grade = "A" if score >= 90 else "B" if score >= 80 else "C"
```

### Truthy and Falsy Values

```python
# Falsy values (evaluate to False)
print(bool(False))   # False
print(bool(None))    # False
print(bool(0))       # False
print(bool(0.0))     # False
print(bool(""))      # False (empty string)
print(bool([]))      # False (empty list)
print(bool({}))      # False (empty dict)
print(bool(()))      # False (empty tuple)
print(bool(set()))   # False (empty set)

# Truthy values (everything else)
print(bool(True))    # True
print(bool(1))       # True
print(bool(-1))      # True
print(bool("hello")) # True
print(bool([1, 2]))  # True

# Practical use
name = input("Enter your name: ")
if name:  # Checks if name is not empty
    print(f"Hello, {name}!")
else:
    print("Name cannot be empty")
```

---

## Loops

### for Loop

Iterate over a sequence (list, tuple, string, range, etc.).

#### Basic for Loop

```python
# Iterate over list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Output:
# apple
# banana
# cherry
```

#### Using range()

```python
# range(stop) - from 0 to stop-1
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(start, stop)
for i in range(2, 6):
    print(i)  # 2, 3, 4, 5

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# Reverse
for i in range(10, 0, -1):
    print(i)  # 10, 9, 8, ..., 1
```

#### Iterating with Index

```python
fruits = ["apple", "banana", "cherry"]

# Method 1: Using enumerate()
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Method 2: Using range and len
for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")

# enumerate with custom start
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")
```

#### Iterating Over Strings

```python
text = "Python"
for char in text:
    print(char)  # P, y, t, h, o, n
```

#### Iterating Over Dictionaries

```python
student = {"name": "Alice", "age": 25, "grade": "A"}

# Iterate over keys (default)
for key in student:
    print(key)

# Iterate over values
for value in student.values():
    print(value)

# Iterate over key-value pairs
for key, value in student.items():
    print(f"{key}: {value}")
```

#### Nested for Loops

```python
# Multiplication table
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} × {j} = {i*j}")
    print()  # Blank line after each row

# Matrix iteration
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for element in row:
        print(element, end=' ')
    print()
```

### while Loop

Execute block while condition is True.

#### Basic while Loop

```python
count = 0
while count < 5:
    print(count)
    count += 1

# Output: 0, 1, 2, 3, 4
```

#### User Input Loop

```python
# Continue until correct input
password = ""
while password != "python123":
    password = input("Enter password: ")
    
print("Access granted!")
```

#### Infinite Loop (with break)

```python
while True:
    command = input("Enter command (q to quit): ")
    if command == 'q':
        break
    print(f"You entered: {command}")
```

#### while-else

```python
count = 0
while count < 5:
    print(count)
    count += 1
else:
    print("Loop completed normally")

# else block runs if loop wasn't broken
```

---

## Loop Control Statements

### break Statement

Exit the loop immediately.

```python
# Find first even number
numbers = [1, 3, 5, 8, 9, 10]
for num in numbers:
    if num % 2 == 0:
        print(f"First even number: {num}")
        break

# Search in list
names = ["Alice", "Bob", "Charlie", "David"]
search = "Charlie"
for name in names:
    if name == search:
        print(f"Found: {name}")
        break
else:
    print(f"{search} not found")
```

### continue Statement

Skip rest of current iteration, continue with next.

```python
# Print odd numbers only
for i in range(10):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(i)  # 1, 3, 5, 7, 9

# Skip negative numbers
numbers = [1, -2, 3, -4, 5, -6]
for num in numbers:
    if num < 0:
        continue
    print(num)  # 1, 3, 5
```

### pass Statement

Do nothing (placeholder).

```python
# Placeholder for future code
for i in range(5):
    if i == 3:
        pass  # TODO: implement special case
    else:
        print(i)

# Empty function (won't cause syntax error)
def future_function():
    pass  # Will implement later

# Empty class
class MyClass:
    pass
```

### else Clause in Loops

Executes if loop completes normally (not broken).

```python
# Check if number is prime
number = 17
for i in range(2, number):
    if number % i == 0:
        print(f"{number} is not prime")
        break
else:
    print(f"{number} is prime")

# Search with else
items = [1, 2, 3, 4, 5]
search = 6
for item in items:
    if item == search:
        print("Found!")
        break
else:
    print("Not found!")  # Executes if not found
```

---

## Comprehensions

Concise way to create lists, sets, dictionaries.

### List Comprehensions

```python
# Basic syntax: [expression for item in iterable]

# Squares
squares = [x**2 for x in range(1, 6)]
# [1, 4, 9, 16, 25]

# With condition: [expression for item in iterable if condition]

# Even squares
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
# [4, 16, 36, 64, 100]

# Transform strings
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
# ['HELLO', 'WORLD', 'PYTHON']

# Nested comprehension
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
# [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flat = [item for sublist in nested for item in sublist]
# [1, 2, 3, 4, 5, 6]

# if-else in comprehension
numbers = [1, 2, 3, 4, 5]
result = ["even" if x % 2 == 0 else "odd" for x in numbers]
# ['odd', 'even', 'odd', 'even', 'odd']
```

### Set Comprehensions

```python
# Same syntax as list, but with {}
squares = {x**2 for x in range(1, 6)}
# {1, 4, 9, 16, 25}

# Remove duplicates
numbers = [1, 2, 2, 3, 3, 4]
unique = {x for x in numbers}
# {1, 2, 3, 4}

# First letter of each word
words = ["apple", "banana", "cherry", "avocado"]
first_letters = {word[0] for word in words}
# {'a', 'b', 'c'}
```

### Dictionary Comprehensions

```python
# Basic syntax: {key: value for item in iterable}

# Squares dictionary
squares = {x: x**2 for x in range(1, 6)}
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Word lengths
words = ["apple", "banana", "cherry"]
lengths = {word: len(word) for word in words}
# {'apple': 5, 'banana': 6, 'cherry': 6}

# Swap keys and values
original = {"a": 1, "b": 2, "c": 3}
swapped = {v: k for k, v in original.items()}
# {1: 'a', 2: 'b', 3: 'c'}

# Filter dictionary
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}
high_scores = {name: score for name, score in scores.items() if score >= 80}
# {'Alice': 85, 'Bob': 92}
```

### Generator Expressions

Like list comprehensions, but create generators (memory efficient).

```python
# Use () instead of []
squares_gen = (x**2 for x in range(1, 1000000))

# Doesn't create list in memory, generates values on-demand
for square in squares_gen:
    print(square)
    if square > 100:
        break

# Convert to list if needed
squares_list = list((x**2 for x in range(1, 6)))
```

---

## Pattern Matching (Python 3.10+)

Structural pattern matching using match-case.

```python
# Basic match-case
def http_status(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Unknown"

print(http_status(200))  # OK

# Match with conditions
def categorize_age(age):
    match age:
        case n if n < 0:
            return "Invalid"
        case n if n < 13:
            return "Child"
        case n if n < 20:
            return "Teenager"
        case n if n < 60:
            return "Adult"
        case _:
            return "Senior"

# Pattern matching with structures
def process_command(command):
    match command:
        case ["quit"]:
            return "Quitting..."
        case ["load", filename]:
            return f"Loading {filename}"
        case ["save", filename]:
            return f"Saving {filename}"
        case _:
            return "Unknown command"

print(process_command(["load", "data.txt"]))  # Loading data.txt
```

---

## Practice Exercises

### Exercise 1: FizzBuzz
```python
# Print numbers 1-100, but:
# - Print "Fizz" for multiples of 3
# - Print "Buzz" for multiples of 5
# - Print "FizzBuzz" for multiples of both

for i in range(1, 101):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

### Exercise 2: Prime Number Checker
```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Test
number = 17
if is_prime(number):
    print(f"{number} is prime")
else:
    print(f"{number} is not prime")
```

### Exercise 3: Pattern Printing
```python
# Right triangle
n = 5
for i in range(1, n + 1):
    print("* " * i)

# Output:
# * 
# * * 
# * * * 
# * * * * 
# * * * * * 

# Pyramid
n = 5
for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)

# Output:
#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * * 
```

### Exercise 4: Factorial
```python
# Using for loop
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(5))  # 120

# Using while loop
def factorial_while(n):
    result = 1
    while n > 0:
        result *= n
        n -= 1
    return result
```

### Exercise 5: Find Largest Element
```python
numbers = [23, 45, 12, 67, 34, 89, 10]

# Method 1: Using max()
largest = max(numbers)

# Method 2: Using loop
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

print(f"Largest: {largest}")
```

### Exercise 6: Sum of Digits
```python
def sum_of_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

print(sum_of_digits(12345))  # 15
```

### Exercise 7: Palindrome Checker
```python
def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return text == text[::-1]

print(is_palindrome("A man a plan a canal Panama"))  # True
print(is_palindrome("hello"))  # False
```

### Exercise 8: List Comprehension Challenges
```python
# 1. Even numbers from 1-20
evens = [x for x in range(1, 21) if x % 2 == 0]

# 2. Squares of odd numbers
odd_squares = [x**2 for x in range(1, 11) if x % 2 != 0]

# 3. Common elements in two lists
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = [x for x in list1 if x in list2]

# 4. Flatten and filter
nested = [[1, 2], [3, 4], [5, 6]]
filtered = [item for sublist in nested for item in sublist if item % 2 == 0]
```

---

## Real-World Scenarios

### Grade Calculator
```python
def calculate_grade(scores):
    average = sum(scores) / len(scores)
    
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

student_scores = [85, 90, 78, 92, 88]
grade = calculate_grade(student_scores)
print(f"Grade: {grade}")
```

### Menu-Driven Program
```python
def calculator():
    while True:
        print("\n=== Calculator ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        
        choice = input("Enter choice (1-5): ")
        
        if choice == '5':
            print("Goodbye!")
            break
        
        if choice in ['1', '2', '3', '4']:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            
            if choice == '1':
                print(f"Result: {a + b}")
            elif choice == '2':
                print(f"Result: {a - b}")
            elif choice == '3':
                print(f"Result: {a * b}")
            elif choice == '4':
                if b != 0:
                    print(f"Result: {a / b}")
                else:
                    print("Error: Division by zero")
        else:
            print("Invalid choice!")
```

### Number Guessing Game
```python
import random

def guessing_game():
    number = random.randint(1, 100)
    attempts = 0
    
    print("I'm thinking of a number between 1 and 100")
    
    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1
        
        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"Correct! You got it in {attempts} attempts!")
            break
```

---

## Key Takeaways 🎯

1. Use **if-elif-else** for decision making
2. Use **for** loops when you know iterations, **while** for unknown
3. **break** exits loop, **continue** skips iteration, **pass** does nothing
4. **Comprehensions** create concise, readable code
5. **else** with loops runs if loop completes normally
6. Use **truthy/falsy** values for cleaner conditions

---

## Common Mistakes to Avoid ❌

```python
# Mistake 1: Infinite loop
# while True:  # Never breaks!
#     print("Hello")

# Mistake 2: Modifying list while iterating
numbers = [1, 2, 3, 4, 5]
# for num in numbers:
#     numbers.remove(num)  # DON'T DO THIS

# Correct way
numbers = [num for num in numbers if num > 2]

# Mistake 3: Off-by-one errors
for i in range(len(numbers)):  # Correct
    print(numbers[i])
# range(len(numbers) + 1)  # ERROR! Index out of range

# Mistake 4: Using = instead of ==
x = 5
# if x = 10:  # ERROR! This is assignment
if x == 10:  # Correct - comparison
    print("x is 10")
```

---

## Next Steps

Master control flow and move to **[04-Functions.md](./04-Functions.md)** to learn about functions, lambda, and generators!

---

**Happy Coding! 🚀**
