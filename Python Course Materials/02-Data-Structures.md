# 02 - Data Structures 📦

## Table of Contents
- [Introduction to Data Structures](#introduction-to-data-structures)
- [Lists](#lists)
- [Tuples](#tuples)
- [Sets](#sets)
- [Dictionaries](#dictionaries)
- [Choosing the Right Data Structure](#choosing-the-right-data-structure)
- [Practice Exercises](#practice-exercises)

---

## Introduction to Data Structures

Data structures are ways to organize and store data efficiently. Python provides four main built-in data structures:

| Data Structure | Ordered | Mutable | Duplicates | Syntax |
|---------------|---------|---------|------------|--------|
| **List** | ✅ Yes | ✅ Yes | ✅ Yes | `[1, 2, 3]` |
| **Tuple** | ✅ Yes | ❌ No | ✅ Yes | `(1, 2, 3)` |
| **Set** | ❌ No | ✅ Yes | ❌ No | `{1, 2, 3}` |
| **Dictionary** | ✅ Yes* | ✅ Yes | ❌ No (keys) | `{'a': 1}` |

*Dictionaries maintain insertion order since Python 3.7+

---

## Lists

**Lists** are ordered, mutable collections that can contain duplicate elements.

### Creating Lists

```python
# Empty list
empty_list = []
empty_list = list()

# List with elements
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
nested = [[1, 2], [3, 4], [5, 6]]

# List from range
numbers = list(range(1, 6))  # [1, 2, 3, 4, 5]
```

### Accessing Elements

```python
fruits = ["apple", "banana", "cherry", "date"]

# Indexing (0-based)
print(fruits[0])   # 'apple'
print(fruits[-1])  # 'date' (last element)
print(fruits[-2])  # 'cherry'

# Slicing [start:end:step]
print(fruits[1:3])   # ['banana', 'cherry']
print(fruits[:2])    # ['apple', 'banana']
print(fruits[2:])    # ['cherry', 'date']
print(fruits[::2])   # ['apple', 'cherry']
print(fruits[::-1])  # ['date', 'cherry', 'banana', 'apple']
```

### Modifying Lists

```python
numbers = [1, 2, 3, 4, 5]

# Change element
numbers[0] = 10  # [10, 2, 3, 4, 5]

# Change multiple elements
numbers[1:3] = [20, 30]  # [10, 20, 30, 4, 5]

# Append (add to end)
numbers.append(6)  # [10, 20, 30, 4, 5, 6]

# Insert at position
numbers.insert(0, 0)  # [0, 10, 20, 30, 4, 5, 6]

# Extend (add multiple elements)
numbers.extend([7, 8, 9])  # [0, 10, 20, 30, 4, 5, 6, 7, 8, 9]

# Remove by value
numbers.remove(10)  # [0, 20, 30, 4, 5, 6, 7, 8, 9]

# Remove by index
del numbers[0]  # [20, 30, 4, 5, 6, 7, 8, 9]

# Pop (remove and return last element)
last = numbers.pop()  # 9, list becomes [20, 30, 4, 5, 6, 7, 8]

# Pop at index
first = numbers.pop(0)  # 20, list becomes [30, 4, 5, 6, 7, 8]

# Clear all elements
numbers.clear()  # []
```

### List Methods

```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# Count occurrences
print(numbers.count(1))  # 2

# Find index
print(numbers.index(4))  # 2 (first occurrence)

# Sort (modifies list)
numbers.sort()  # [1, 1, 2, 3, 4, 5, 6, 9]
numbers.sort(reverse=True)  # [9, 6, 5, 4, 3, 2, 1, 1]

# Sorted (returns new list)
original = [3, 1, 4, 1, 5]
sorted_list = sorted(original)  # [1, 1, 3, 4, 5]
# original is unchanged

# Reverse
numbers.reverse()  # [1, 1, 2, 3, 4, 5, 6, 9]

# Copy
new_list = numbers.copy()
# or
new_list = numbers[:]
```

### List Operations

```python
# Concatenation
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2  # [1, 2, 3, 4, 5, 6]

# Repetition
repeated = [0] * 5  # [0, 0, 0, 0, 0]

# Membership
print(3 in [1, 2, 3])  # True
print(5 not in [1, 2, 3])  # True

# Length
print(len([1, 2, 3, 4]))  # 4

# Min, Max, Sum
numbers = [1, 5, 3, 9, 2]
print(min(numbers))  # 1
print(max(numbers))  # 9
print(sum(numbers))  # 20
```

### List Comprehensions (Preview)

```python
# Create list of squares
squares = [x**2 for x in range(1, 6)]  # [1, 4, 9, 16, 25]

# Filter even numbers
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# Transform strings
words = ["hello", "world"]
upper = [word.upper() for word in words]  # ['HELLO', 'WORLD']
```

### Nested Lists (2D Arrays)

```python
# Matrix (2D list)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Access elements
print(matrix[0][0])  # 1
print(matrix[1][2])  # 6

# Iterate through matrix
for row in matrix:
    for element in row:
        print(element, end=' ')
    print()
```

---

## Tuples

**Tuples** are ordered, immutable collections that can contain duplicates.

### Creating Tuples

```python
# Empty tuple
empty_tuple = ()
empty_tuple = tuple()

# Tuple with elements
numbers = (1, 2, 3, 4, 5)
mixed = (1, "hello", 3.14, True)

# Single element tuple (note the comma!)
single = (5,)  # Tuple
not_tuple = (5)  # Integer!

# Without parentheses (tuple packing)
coordinates = 10, 20, 30
```

### Accessing Tuple Elements

```python
fruits = ("apple", "banana", "cherry", "date")

# Indexing and slicing (same as lists)
print(fruits[0])    # 'apple'
print(fruits[-1])   # 'date'
print(fruits[1:3])  # ('banana', 'cherry')
print(fruits[::-1])  # ('date', 'cherry', 'banana', 'apple')
```

### Why Use Tuples?

```python
# 1. Immutability (data protection)
config = ("localhost", 8080, "production")
# config[0] = "0.0.0.0"  # ERROR! Cannot modify

# 2. Dictionary keys (must be immutable)
locations = {
    (40.7128, 74.0060): "New York",
    (51.5074, 0.1278): "London"
}

# 3. Multiple return values
def get_user():
    return "Alice", 25, "alice@email.com"

name, age, email = get_user()  # Tuple unpacking

# 4. Faster than lists (performance)
import sys
list_obj = [1, 2, 3]
tuple_obj = (1, 2, 3)
print(sys.getsizeof(tuple_obj) < sys.getsizeof(list_obj))  # True
```

### Tuple Methods (Limited)

```python
numbers = (1, 2, 3, 2, 4, 2, 5)

# Count
print(numbers.count(2))  # 3

# Index
print(numbers.index(3))  # 2

# Length
print(len(numbers))  # 7
```

### Tuple Unpacking

```python
# Basic unpacking
coordinates = (10, 20, 30)
x, y, z = coordinates
print(x, y, z)  # 10 20 30

# Swapping values
a, b = 5, 10
a, b = b, a  # Now a=10, b=5

# Extended unpacking (Python 3+)
numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print(first)   # 1
print(middle)  # [2, 3, 4]
print(last)    # 5
```

### Converting Between Lists and Tuples

```python
# List to tuple
my_list = [1, 2, 3]
my_tuple = tuple(my_list)

# Tuple to list
my_tuple = (1, 2, 3)
my_list = list(my_tuple)
```

---

## Sets

**Sets** are unordered collections of unique elements (no duplicates).

### Creating Sets

```python
# Empty set (must use set(), not {})
empty_set = set()

# Set with elements
numbers = {1, 2, 3, 4, 5}
mixed = {1, "hello", 3.14, True}

# From list (removes duplicates)
numbers = set([1, 2, 2, 3, 3, 3])  # {1, 2, 3}

# From string
letters = set("hello")  # {'h', 'e', 'l', 'o'}
```

### Set Operations

```python
# Add element
fruits = {"apple", "banana"}
fruits.add("cherry")  # {'apple', 'banana', 'cherry'}

# Add multiple elements
fruits.update(["date", "elderberry"])

# Remove element (raises error if not found)
fruits.remove("apple")

# Discard (no error if not found)
fruits.discard("grape")  # No error

# Pop (remove arbitrary element)
element = fruits.pop()

# Clear all elements
fruits.clear()

# Copy
new_set = fruits.copy()
```

### Mathematical Set Operations

```python
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

# Union (all elements from both)
print(A | B)  # {1, 2, 3, 4, 5, 6, 7, 8}
print(A.union(B))

# Intersection (common elements)
print(A & B)  # {4, 5}
print(A.intersection(B))

# Difference (in A but not in B)
print(A - B)  # {1, 2, 3}
print(A.difference(B))

# Symmetric Difference (in A or B, but not both)
print(A ^ B)  # {1, 2, 3, 6, 7, 8}
print(A.symmetric_difference(B))

# Subset and Superset
C = {1, 2, 3}
D = {1, 2, 3, 4, 5}
print(C.issubset(D))    # True (C ⊆ D)
print(D.issuperset(C))  # True (D ⊇ C)
print(C.isdisjoint(D))  # False (have common elements)
```

### Set Comprehensions

```python
# Squares of even numbers
squares = {x**2 for x in range(10) if x % 2 == 0}
# {0, 4, 16, 36, 64}

# Unique characters
text = "hello world"
unique_chars = {char for char in text if char != ' '}
```

### Frozen Sets (Immutable)

```python
# Cannot be modified after creation
immutable_set = frozenset([1, 2, 3, 4])
# immutable_set.add(5)  # ERROR!

# Can be used as dictionary keys
data = {
    frozenset([1, 2]): "Set A",
    frozenset([3, 4]): "Set B"
}
```

---

## Dictionaries

**Dictionaries** are ordered (Python 3.7+) collections of key-value pairs.

### Creating Dictionaries

```python
# Empty dictionary
empty_dict = {}
empty_dict = dict()

# Dictionary with elements
student = {
    "name": "Alice",
    "age": 25,
    "grade": "A",
    "courses": ["Math", "Physics"]
}

# Using dict() constructor
person = dict(name="Bob", age=30, city="NYC")

# From list of tuples
pairs = [("a", 1), ("b", 2), ("c", 3)]
my_dict = dict(pairs)  # {'a': 1, 'b': 2, 'c': 3}
```

### Accessing Dictionary Elements

```python
student = {"name": "Alice", "age": 25, "grade": "A"}

# Using key
print(student["name"])  # 'Alice'
# print(student["address"])  # ERROR! KeyError

# Using get() (safer, returns None if key not found)
print(student.get("name"))     # 'Alice'
print(student.get("address"))  # None
print(student.get("address", "Not Found"))  # 'Not Found'

# Get all keys
print(student.keys())    # dict_keys(['name', 'age', 'grade'])

# Get all values
print(student.values())  # dict_values(['Alice', 25, 'A'])

# Get all items (key-value pairs)
print(student.items())   # dict_items([('name', 'Alice'), ...])
```

### Modifying Dictionaries

```python
student = {"name": "Alice", "age": 25}

# Add/Update element
student["grade"] = "A"   # Add new key-value
student["age"] = 26      # Update existing value

# Update multiple items
student.update({"city": "NYC", "major": "CS"})

# Remove by key
del student["city"]

# Pop (remove and return value)
grade = student.pop("grade")  # 'A'

# Pop item (remove and return last key-value pair)
last_item = student.popitem()

# Clear all items
student.clear()
```

### Dictionary Methods

```python
student = {"name": "Alice", "age": 25, "grade": "A"}

# Check if key exists
print("name" in student)      # True
print("address" in student)   # False

# Get with default
age = student.setdefault("age", 0)     # 25 (exists)
city = student.setdefault("city", "Unknown")  # "Unknown" (added)

# Copy
new_dict = student.copy()

# Merge dictionaries (Python 3.9+)
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = dict1 | dict2  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# Or using update
dict1.update(dict2)
```

### Iterating Through Dictionaries

```python
student = {"name": "Alice", "age": 25, "grade": "A"}

# Iterate over keys
for key in student:
    print(key)

# Iterate over values
for value in student.values():
    print(value)

# Iterate over key-value pairs
for key, value in student.items():
    print(f"{key}: {value}")
```

### Dictionary Comprehensions

```python
# Squares dictionary
squares = {x: x**2 for x in range(1, 6)}
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Swap keys and values
original = {"a": 1, "b": 2, "c": 3}
swapped = {value: key for key, value in original.items()}
# {1: 'a', 2: 'b', 3: 'c'}

# Filter dictionary
scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95}
high_scorers = {name: score for name, score in scores.items() if score >= 90}
# {'Bob': 92, 'David': 95}
```

### Nested Dictionaries

```python
# Students database
students = {
    "student1": {
        "name": "Alice",
        "age": 25,
        "grades": [85, 90, 92]
    },
    "student2": {
        "name": "Bob",
        "age": 23,
        "grades": [78, 85, 88]
    }
}

# Access nested data
print(students["student1"]["name"])  # 'Alice'
print(students["student2"]["grades"][0])  # 78

# Iterate nested dictionary
for student_id, info in students.items():
    print(f"{student_id}: {info['name']}, Age: {info['age']}")
```

---

## Choosing the Right Data Structure

### Decision Guide

```
Need to store multiple items?
│
├─ Need key-value pairs?
│  └─ Use DICTIONARY
│
├─ Need unique items only?
│  ├─ Need to modify?
│  │  └─ Use SET
│  └─ Don't need to modify?
│     └─ Use FROZENSET
│
└─ Need ordered collection?
   ├─ Need to modify?
   │  └─ Use LIST
   └─ Don't need to modify?
      └─ Use TUPLE
```

### Use Cases

**Lists**: When you need...
- Ordered collection
- Ability to modify elements
- Duplicates allowed
- Example: Shopping cart, student grades

**Tuples**: When you need...
- Ordered collection
- Immutable data (protection)
- Dictionary keys
- Example: Coordinates, database records

**Sets**: When you need...
- Unique elements only
- Fast membership testing
- Mathematical set operations
- Example: Unique visitors, tags

**Dictionaries**: When you need...
- Key-value mapping
- Fast lookup by key
- Example: User profiles, configuration, JSON data

---

## Practice Exercises

### Exercise 1: List Manipulation
```python
# Remove duplicates from list (preserving order)
def remove_duplicates(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

numbers = [1, 2, 2, 3, 4, 4, 5]
print(remove_duplicates(numbers))  # [1, 2, 3, 4, 5]
```

### Exercise 2: Tuple Operations
```python
# Find min and max from tuple
def min_max(tup):
    return min(tup), max(tup)

numbers = (5, 2, 8, 1, 9, 3)
minimum, maximum = min_max(numbers)
print(f"Min: {minimum}, Max: {maximum}")  # Min: 1, Max: 9
```

### Exercise 3: Set Operations
```python
# Find common elements in multiple lists
def find_common(*lists):
    sets = [set(lst) for lst in lists]
    return set.intersection(*sets)

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
list3 = [4, 5, 6, 7, 8]
print(find_common(list1, list2, list3))  # {4, 5}
```

### Exercise 4: Dictionary Operations
```python
# Count word frequency
def word_frequency(text):
    words = text.lower().split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq

text = "hello world hello python world"
print(word_frequency(text))
# {'hello': 2, 'world': 2, 'python': 1}

# Or using dict comprehension
from collections import Counter
freq = Counter(text.split())
```

### Exercise 5: Nested Structures
```python
# Student grades management
students = {
    "Alice": [85, 90, 92],
    "Bob": [78, 85, 88],
    "Charlie": [92, 95, 98]
}

# Calculate average for each student
averages = {name: sum(grades)/len(grades) 
           for name, grades in students.items()}
print(averages)

# Find top student
top_student = max(averages, key=averages.get)
print(f"Top student: {top_student}")
```

---

## Common Patterns & Tricks

### List Tricks
```python
# Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flat = [item for sublist in nested for item in sublist]
# [1, 2, 3, 4, 5, 6]

# Zip two lists
names = ["Alice", "Bob", "Charlie"]
scores = [85, 90, 95]
combined = list(zip(names, scores))
# [('Alice', 85), ('Bob', 90), ('Charlie', 95)]

# Unzip
names, scores = zip(*combined)
```

### Dictionary Tricks
```python
# Default dict (avoid KeyError)
from collections import defaultdict
counts = defaultdict(int)  # Default value is 0
counts["apple"] += 1  # No error, starts at 0

# Invert dictionary
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
```

---

## Key Takeaways 🎯

1. **Lists** are mutable and ordered → use for general collections
2. **Tuples** are immutable → use for fixed data
3. **Sets** have unique elements → use for membership and math operations
4. **Dictionaries** map keys to values → use for fast lookups
5. Use **comprehensions** for concise code
6. Choose the right structure based on your needs

---

## Common Mistakes to Avoid ❌

```python
# Mistake 1: Modifying list while iterating
numbers = [1, 2, 3, 4, 5]
# for num in numbers:
#     numbers.remove(num)  # DON'T DO THIS!

# Correct way
numbers = [num for num in numbers if num > 3]

# Mistake 2: Single element tuple without comma
single = (5)   # This is an integer!
single = (5,)  # This is a tuple

# Mistake 3: Empty set using {}
empty = {}  # This is a dictionary!
empty = set()  # This is a set

# Mistake 4: Using mutable objects as dictionary keys
# my_dict = {[1, 2]: "value"}  # ERROR! Lists are mutable
my_dict = {(1, 2): "value"}  # Correct, tuples are immutable
```

---

## Next Steps

Now that you understand data structures, proceed to **[03-Control-Flow.md](./03-Control-Flow.md)** to learn about decision making and loops!

---

**Happy Coding! 🚀**
