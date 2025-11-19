# 05 - Object-Oriented Programming (OOP) 🎯

## Table of Contents
- [Introduction to OOP](#introduction-to-oop)
- [Classes and Objects](#classes-and-objects)
- [Methods](#methods)
- [Inheritance](#inheritance)
- [Polymorphism](#polymorphism)
- [Encapsulation](#encapsulation)
- [Exception Handling](#exception-handling)
- [Regular Expressions](#regular-expressions)
- [Practice Exercises](#practice-exercises)

---

## Introduction to OOP

**Object-Oriented Programming (OOP)** organizes code around objects that combine data and behavior.

### Four Pillars of OOP

1. **Encapsulation** - Bundle data and methods together
2. **Inheritance** - Create new classes from existing ones
3. **Polymorphism** - Same interface, different implementations
4. **Abstraction** - Hide complex implementation details

### Why OOP?

✅ **Code Reusability** - Inherit from existing classes  
✅ **Modularity** - Organize code into logical units  
✅ **Maintainability** - Easier to update and debug  
✅ **Real-world Modeling** - Represent real entities  

---

## Classes and Objects

### Creating a Class

```python
# Class definition
class Dog:
    """A simple Dog class"""
    
    # Class attribute (shared by all instances)
    species = "Canis familiaris"
    
    # Constructor (initializer)
    def __init__(self, name, age):
        # Instance attributes (unique to each instance)
        self.name = name
        self.age = age
    
    # Instance method
    def bark(self):
        return f"{self.name} says Woof!"
    
    # Another instance method
    def description(self):
        return f"{self.name} is {self.age} years old"

# Creating objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

# Accessing attributes
print(dog1.name)      # Buddy
print(dog2.age)       # 5
print(dog1.species)   # Canis familiaris

# Calling methods
print(dog1.bark())         # Buddy says Woof!
print(dog2.description())  # Max is 5 years old
```

### The `self` Parameter

```python
class Person:
    def __init__(self, name, age):
        self.name = name  # self refers to the instance
        self.age = age
    
    def greet(self):
        # self allows access to instance attributes
        return f"Hi, I'm {self.name}"

person = Person("Alice", 25)
print(person.greet())  # Hi, I'm Alice
```

### Class vs Instance Attributes

```python
class Car:
    # Class attribute (shared)
    wheels = 4
    
    def __init__(self, brand, color):
        # Instance attributes (unique)
        self.brand = brand
        self.color = color

car1 = Car("Toyota", "Red")
car2 = Car("Honda", "Blue")

print(car1.wheels)  # 4 (from class)
print(car2.wheels)  # 4 (from class)

# Modify class attribute
Car.wheels = 6
print(car1.wheels)  # 6
print(car2.wheels)  # 6

# Modify instance attribute
car1.color = "Green"
print(car1.color)   # Green
print(car2.color)   # Blue (unchanged)
```

### String Representation

```python
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    # String representation for users
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    
    # String representation for developers
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

book = Book("1984", "George Orwell", 328)
print(str(book))   # '1984' by George Orwell
print(repr(book))  # Book('1984', 'George Orwell', 328)
print(book)        # Calls __str__
```

---

## Methods

### Instance Methods

Operate on instance data.

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    # Instance method
    def deposit(self, amount):
        self.balance += amount
        return f"Deposited ${amount}. New balance: ${self.balance}"
    
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        self.balance -= amount
        return f"Withdrew ${amount}. New balance: ${self.balance}"

account = BankAccount("Alice", 1000)
print(account.deposit(500))   # Deposited $500. New balance: $1500
print(account.withdraw(200))  # Withdrew $200. New balance: $1300
```

### Class Methods

Operate on class data (use `@classmethod` decorator).

```python
class Student:
    # Class attribute
    total_students = 0
    
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
        Student.total_students += 1
    
    # Class method
    @classmethod
    def get_total_students(cls):
        return f"Total students: {cls.total_students}"
    
    # Class method as alternative constructor
    @classmethod
    def from_string(cls, student_str):
        name, grade = student_str.split(',')
        return cls(name, int(grade))

# Regular instantiation
student1 = Student("Alice", 90)
student2 = Student("Bob", 85)

# Using class method
print(Student.get_total_students())  # Total students: 2

# Alternative constructor
student3 = Student.from_string("Charlie,88")
print(student3.name)   # Charlie
print(student3.grade)  # 88
```

### Static Methods

Don't operate on instance or class data (use `@staticmethod` decorator).

```python
class MathOperations:
    
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
    
    @staticmethod
    def is_even(num):
        return num % 2 == 0

# Call without creating instance
print(MathOperations.add(5, 3))        # 8
print(MathOperations.multiply(4, 7))   # 28
print(MathOperations.is_even(10))      # True
```

### Property Decorators (Getters/Setters)

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    # Getter
    @property
    def celsius(self):
        return self._celsius
    
    # Setter
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    # Computed property
    @property
    def fahrenheit(self):
        return (self._celsius * 9/5) + 32

temp = Temperature(25)
print(temp.celsius)      # 25
print(temp.fahrenheit)   # 77.0

temp.celsius = 30        # Uses setter
print(temp.celsius)      # 30

# temp.celsius = -300    # Raises ValueError
```

---

## Inheritance

Create new classes based on existing classes.

### Basic Inheritance

```python
# Parent class (Base class)
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        return "Some generic sound"
    
    def info(self):
        return f"{self.name} is a {self.species}"

# Child class (Derived class)
class Dog(Animal):
    def __init__(self, name, breed):
        # Call parent constructor
        super().__init__(name, "Dog")
        self.breed = breed
    
    # Override parent method
    def make_sound(self):
        return "Woof!"
    
    # Add new method
    def fetch(self):
        return f"{self.name} is fetching the ball"

class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, "Cat")
        self.color = color
    
    def make_sound(self):
        return "Meow!"

# Usage
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers", "Orange")

print(dog.info())        # Buddy is a Dog
print(dog.make_sound())  # Woof!
print(dog.fetch())       # Buddy is fetching the ball

print(cat.info())        # Whiskers is a Cat
print(cat.make_sound())  # Meow!
```

### Method Overriding

```python
class Shape:
    def __init__(self, name):
        self.name = name
    
    def area(self):
        return 0
    
    def description(self):
        return f"This is a {self.name}"

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height
    
    # Override area method
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2

rect = Rectangle(5, 10)
circle = Circle(7)

print(rect.area())        # 50
print(circle.area())      # 153.93804
print(rect.description()) # This is a Rectangle
```

### Multiple Inheritance

```python
class Father:
    def skills(self):
        return "Gardening"

class Mother:
    def skills(self):
        return "Cooking"

class Child(Father, Mother):
    def talents(self):
        # Access parent methods
        return f"I know {Father.skills(self)} and {Mother.skills(self)}"

child = Child()
print(child.skills())    # Gardening (from Father - first in list)
print(child.talents())   # I know Gardening and Cooking

# Method Resolution Order (MRO)
print(Child.__mro__)
```

### super() Function

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def info(self):
        return f"{self.name}, {self.age} years old"

class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        # Call parent constructor
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary
    
    def info(self):
        # Call parent method and extend
        parent_info = super().info()
        return f"{parent_info}, ID: {self.employee_id}"

emp = Employee("Alice", 30, "E001", 50000)
print(emp.info())  # Alice, 30 years old, ID: E001
```

---

## Polymorphism

Same interface, different implementations.

### Method Overriding (Runtime Polymorphism)

```python
class Bird:
    def sound(self):
        return "Generic bird sound"

class Sparrow(Bird):
    def sound(self):
        return "Chirp chirp"

class Duck(Bird):
    def sound(self):
        return "Quack quack"

# Polymorphic behavior
birds = [Bird(), Sparrow(), Duck()]

for bird in birds:
    print(bird.sound())
# Output:
# Generic bird sound
# Chirp chirp
# Quack quack
```

### Duck Typing

"If it walks like a duck and quacks like a duck, it's a duck"

```python
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Duck:
    def speak(self):
        return "Quack!"

# Function works with any object that has speak() method
def animal_sound(animal):
    return animal.speak()

dog = Dog()
cat = Cat()
duck = Duck()

print(animal_sound(dog))   # Woof!
print(animal_sound(cat))   # Meow!
print(animal_sound(duck))  # Quack!
```

### Operator Overloading

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    # Overload + operator
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    # Overload * operator
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    
    # Overload == operator
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(5, 7)

v3 = v1 + v2            # Calls __add__
print(v3)               # Vector(7, 10)

v4 = v1 * 3             # Calls __mul__
print(v4)               # Vector(6, 9)

print(v1 == v2)         # False
print(v1 == Vector(2, 3))  # True
```

---

## Encapsulation

Bundle data and methods, hide internal details.

### Public, Protected, Private

```python
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner           # Public
        self._account_number = "123456"  # Protected (convention)
        self.__balance = balance     # Private (name mangling)
    
    # Public method
    def get_balance(self):
        return self.__balance
    
    # Public method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False
    
    # Private method
    def __validate_transaction(self, amount):
        return amount > 0 and amount <= self.__balance

account = BankAccount("Alice", 1000)

print(account.owner)           # Alice (public)
print(account._account_number) # 123456 (accessible but "protected")
# print(account.__balance)     # ERROR! Private attribute

print(account.get_balance())   # 1000 (access via public method)
account.deposit(500)
print(account.get_balance())   # 1500

# Private attributes are name-mangled
print(account._BankAccount__balance)  # 1500 (not recommended!)
```

### Property-Based Encapsulation

```python
class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age
    
    @property
    def name(self):
        return self._name
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        if value > 150:
            raise ValueError("Age seems unrealistic")
        self._age = value

person = Person("Alice", 25)
print(person.age)     # 25

person.age = 30       # Valid
print(person.age)     # 30

# person.age = -5     # Raises ValueError
# person.age = 200    # Raises ValueError
```

---

## Exception Handling

Handle errors gracefully.

### Basic try-except

```python
# Without exception handling
# x = 10 / 0  # ZeroDivisionError!

# With exception handling
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
    x = 0

print(f"x = {x}")  # x = 0
```

### Multiple Exceptions

```python
try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print(f"Result: {result}")
except ValueError:
    print("Invalid input! Please enter a number")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An error occurred: {e}")
```

### try-except-else-finally

```python
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero")
        return None
    except TypeError:
        print("Error: Invalid types")
        return None
    else:
        # Runs if no exception occurred
        print("Division successful")
        return result
    finally:
        # Always runs (cleanup code)
        print("Operation completed")

print(divide(10, 2))
# Output:
# Division successful
# Operation completed
# 5.0

print(divide(10, 0))
# Output:
# Error: Division by zero
# Operation completed
# None
```

### Raising Exceptions

```python
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age < 18:
        raise Exception("Must be 18 or older")
    return "Valid age"

try:
    print(check_age(25))   # Valid age
    print(check_age(-5))   # Raises ValueError
except ValueError as e:
    print(f"ValueError: {e}")
except Exception as e:
    print(f"Exception: {e}")
```

### Custom Exceptions

```python
class InsufficientFundsError(Exception):
    """Raised when account has insufficient funds"""
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds. Balance: ${self.balance}, "
                f"Withdrawal: ${amount}"
            )
        self.balance -= amount
        return self.balance

account = BankAccount(1000)

try:
    account.withdraw(500)    # OK
    account.withdraw(800)    # Raises custom exception
except InsufficientFundsError as e:
    print(f"Error: {e}")
```

### Context Managers (with statement)

```python
# Without context manager
file = open('data.txt', 'w')
try:
    file.write('Hello')
finally:
    file.close()

# With context manager (better)
with open('data.txt', 'w') as file:
    file.write('Hello')
# File automatically closed

# Custom context manager
class DatabaseConnection:
    def __enter__(self):
        print("Opening database connection")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Closing database connection")
        return False  # Don't suppress exceptions
    
    def query(self, sql):
        print(f"Executing: {sql}")

with DatabaseConnection() as db:
    db.query("SELECT * FROM users")
# Output:
# Opening database connection
# Executing: SELECT * FROM users
# Closing database connection
```

---

## Regular Expressions

Pattern matching in strings.

### Basic Patterns

```python
import re

# Search for pattern
text = "The rain in Spain"
match = re.search(r"rain", text)
if match:
    print("Found:", match.group())  # Found: rain
    print("Position:", match.span())  # Position: (4, 8)

# Find all occurrences
text = "The rain in Spain falls mainly in the plain"
matches = re.findall(r"ain", text)
print(matches)  # ['ain', 'ain', 'ain', 'ain']

# Split by pattern
text = "apple,banana;orange:grape"
fruits = re.split(r'[,;:]', text)
print(fruits)  # ['apple', 'banana', 'orange', 'grape']

# Replace pattern
text = "The rain in Spain"
new_text = re.sub(r"rain", "snow", text)
print(new_text)  # The snow in Spain
```

### Pattern Syntax

```python
import re

# Metacharacters
# . - Any character (except newline)
# ^ - Start of string
# $ - End of string
# * - 0 or more repetitions
# + - 1 or more repetitions
# ? - 0 or 1 repetition
# {m,n} - m to n repetitions
# [] - Character set
# | - OR
# () - Group

# Examples
print(re.findall(r"a.b", "acb adb a1b"))  # ['acb', 'adb', 'a1b']
print(re.findall(r"^The", "The rain"))    # ['The']
print(re.findall(r"rain$", "The rain"))   # ['rain']
print(re.findall(r"ab*", "a ab abb"))     # ['a', 'ab', 'abb']
print(re.findall(r"ab+", "a ab abb"))     # ['ab', 'abb']
print(re.findall(r"ab?", "a ab abb"))     # ['a', 'ab', 'ab']

# Character classes
# \d - Digit [0-9]
# \D - Non-digit
# \w - Word character [a-zA-Z0-9_]
# \W - Non-word character
# \s - Whitespace
# \S - Non-whitespace

text = "Phone: 123-456-7890"
numbers = re.findall(r"\d+", text)
print(numbers)  # ['123', '456', '7890']
```

### Practical Examples

```python
import re

# Validate email
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

print(is_valid_email("user@example.com"))    # True
print(is_valid_email("invalid.email"))       # False

# Extract phone numbers
text = "Contact: 123-456-7890 or 098-765-4321"
phones = re.findall(r'\d{3}-\d{3}-\d{4}', text)
print(phones)  # ['123-456-7890', '098-765-4321']

# Password validation
def is_strong_password(password):
    # At least 8 chars, 1 uppercase, 1 lowercase, 1 digit
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    return True

print(is_strong_password("Password123"))  # True
print(is_strong_password("weak"))         # False

# Extract URLs
text = "Visit https://www.example.com or http://test.org"
urls = re.findall(r'https?://[^\s]+', text)
print(urls)  # ['https://www.example.com', 'http://test.org']
```

---

## Practice Exercises

### Exercise 1: Bank Account System
```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
        self.transactions = []
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transactions.append(f"Deposit: +${amount}")
            return f"Deposited ${amount}"
        return "Invalid amount"
    
    def withdraw(self, amount):
        if amount > self.__balance:
            return "Insufficient funds"
        self.__balance -= amount
        self.transactions.append(f"Withdrawal: -${amount}")
        return f"Withdrew ${amount}"
    
    def get_balance(self):
        return self.__balance
    
    def transaction_history(self):
        return self.transactions

account = BankAccount("Alice", 1000)
print(account.deposit(500))
print(account.withdraw(200))
print(account.get_balance())
print(account.transaction_history())
```

### Exercise 2: Shape Hierarchy
```python
import math

class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement")
    
    def perimeter(self):
        raise NotImplementedError("Subclass must implement")

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        return 2 * math.pi * self.radius

shapes = [Rectangle(5, 10), Circle(7)]
for shape in shapes:
    print(f"Area: {shape.area():.2f}")
    print(f"Perimeter: {shape.perimeter():.2f}")
```

### Exercise 3: Student Management
```python
class Student:
    total_students = 0
    
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.grades = {}
        Student.total_students += 1
    
    def add_grade(self, subject, grade):
        self.grades[subject] = grade
    
    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)
    
    @classmethod
    def get_total_students(cls):
        return cls.total_students
    
    def __str__(self):
        return f"{self.name} (Roll No: {self.roll_no})"

student1 = Student("Alice", 101)
student1.add_grade("Math", 90)
student1.add_grade("Science", 85)
print(student1)
print(f"Average: {student1.average_grade()}")
print(f"Total Students: {Student.get_total_students()}")
```

---

## Key Takeaways 🎯

1. **Classes** define blueprints, **objects** are instances
2. **self** refers to the instance
3. **Inheritance** promotes code reuse
4. **Polymorphism** allows same interface, different behavior
5. **Encapsulation** hides implementation details
6. **Exception handling** makes code robust
7. **Regular expressions** for pattern matching

---

## Next Steps

Master OOP and move to **[07-Data-Science-Libraries.md](./07-Data-Science-Libraries.md)** to learn NumPy and Pandas!

---

**Happy Coding! 🚀**
