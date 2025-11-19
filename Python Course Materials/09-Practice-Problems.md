# 09 - Practice Problems & Solutions 💪

## Table of Contents
- [Pattern Printing](#pattern-printing)
- [Mathematical Problems](#mathematical-problems)
- [String Problems](#string-problems)
- [Array/List Problems](#array-list-problems)
- [Real-Life Scenarios](#real-life-scenarios)
- [Data Structure Problems](#data-structure-problems)
- [Algorithm Challenges](#algorithm-challenges)

---

## Pattern Printing

### Problem 1: Right Triangle

```python
def right_triangle(n):
    """
    Print right triangle pattern
    *
    * *
    * * *
    * * * *
    """
    for i in range(1, n + 1):
        print("* " * i)

right_triangle(5)
```

### Problem 2: Inverted Triangle

```python
def inverted_triangle(n):
    """
    Print inverted triangle
    * * * * *
    * * * *
    * * *
    * *
    *
    """
    for i in range(n, 0, -1):
        print("* " * i)

inverted_triangle(5)
```

### Problem 3: Pyramid

```python
def pyramid(n):
    """
    Print pyramid pattern
        *
       * *
      * * *
     * * * *
    * * * * *
    """
    for i in range(1, n + 1):
        spaces = " " * (n - i)
        stars = "* " * i
        print(spaces + stars)

pyramid(5)
```

### Problem 4: Diamond Pattern

```python
def diamond(n):
    """Print diamond pattern"""
    # Upper half
    for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)
    
    # Lower half
    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + "* " * i)

diamond(5)
```

### Problem 5: Number Triangle

```python
def number_triangle(n):
    """
    Print number triangle
    1
    1 2
    1 2 3
    1 2 3 4
    """
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

number_triangle(5)
```

### Problem 6: Floyd's Triangle

```python
def floyds_triangle(n):
    """
    Print Floyd's triangle
    1
    2 3
    4 5 6
    7 8 9 10
    """
    num = 1
    for i in range(1, n + 1):
        for j in range(i):
            print(num, end=" ")
            num += 1
        print()

floyds_triangle(5)
```

---

## Mathematical Problems

### Problem 1: Swap Two Numbers

```python
# Method 1: Using temporary variable
def swap_temp(a, b):
    temp = a
    a = b
    b = temp
    return a, b

# Method 2: Without temp variable
def swap_arithmetic(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b

# Method 3: Pythonic way
def swap_pythonic(a, b):
    a, b = b, a
    return a, b

print(swap_pythonic(5, 10))  # (10, 5)
```

### Problem 2: Factorial

```python
# Iterative
def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Recursive
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

# Using math module
import math
print(math.factorial(5))  # 120

print(factorial_iterative(5))  # 120
print(factorial_recursive(5))  # 120
```

### Problem 3: Check Palindrome Number

```python
def is_palindrome_number(n):
    """Check if number is palindrome"""
    original = n
    reversed_num = 0
    
    while n > 0:
        digit = n % 10
        reversed_num = reversed_num * 10 + digit
        n //= 10
    
    return original == reversed_num

# Alternative
def is_palindrome_str(n):
    s = str(n)
    return s == s[::-1]

print(is_palindrome_number(121))  # True
print(is_palindrome_number(123))  # False
```

### Problem 4: Prime Number Check

```python
def is_prime(n):
    """Check if number is prime"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    
    return True

print(is_prime(17))  # True
print(is_prime(18))  # False
```

### Problem 5: Fibonacci Sequence

```python
def fibonacci_sequence(n):
    """Generate first n Fibonacci numbers"""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    
    return fib

print(fibonacci_sequence(10))
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

### Problem 6: GCD and LCM

```python
def gcd(a, b):
    """Find Greatest Common Divisor"""
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    """Find Least Common Multiple"""
    return (a * b) // gcd(a, b)

print(gcd(48, 18))  # 6
print(lcm(12, 15))  # 60
```

### Problem 7: Armstrong Number

```python
def is_armstrong(n):
    """Check if number is Armstrong number"""
    # Armstrong: sum of cubes of digits equals number
    # e.g., 153 = 1³ + 5³ + 3³
    num_str = str(n)
    num_digits = len(num_str)
    
    total = sum(int(digit) ** num_digits for digit in num_str)
    return total == n

print(is_armstrong(153))  # True
print(is_armstrong(370))  # True
print(is_armstrong(123))  # False
```

---

## String Problems

### Problem 1: Reverse Words in Sentence

```python
def reverse_words(sentence):
    """Reverse words in sentence"""
    words = sentence.split()
    return ' '.join(reversed(words))

# Alternative
def reverse_words_manual(sentence):
    return ' '.join(sentence.split()[::-1])

print(reverse_words("Hello World Python"))
# Output: "Python World Hello"
```

### Problem 2: Check Anagram

```python
def are_anagrams(str1, str2):
    """Check if two strings are anagrams"""
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    return sorted(str1) == sorted(str2)

# Using Counter
from collections import Counter
def are_anagrams_counter(str1, str2):
    return Counter(str1.lower()) == Counter(str2.lower())

print(are_anagrams("listen", "silent"))  # True
print(are_anagrams("Hello", "world"))    # False
```

### Problem 3: Remove Duplicates from String

```python
def remove_duplicates_str(s):
    """Remove duplicate characters from string"""
    # Method 1: Using set (loses order)
    # return ''.join(set(s))
    
    # Method 2: Preserving order
    seen = set()
    result = []
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return ''.join(result)

# Method 3: Using dict.fromkeys (preserves order in Python 3.7+)
def remove_duplicates_dict(s):
    return ''.join(dict.fromkeys(s))

print(remove_duplicates_str("programming"))  # "progamin"
```

### Problem 4: Count Vowels and Consonants

```python
def count_vowels_consonants(s):
    """Count vowels and consonants"""
    s = s.lower()
    vowels = "aeiou"
    
    vowel_count = sum(1 for char in s if char in vowels)
    consonant_count = sum(1 for char in s if char.isalpha() and char not in vowels)
    
    return vowel_count, consonant_count

v, c = count_vowels_consonants("Hello World")
print(f"Vowels: {v}, Consonants: {c}")  # Vowels: 3, Consonants: 7
```

### Problem 5: Longest Word in Sentence

```python
def longest_word(sentence):
    """Find longest word in sentence"""
    words = sentence.split()
    return max(words, key=len)

# Or get all longest words
def all_longest_words(sentence):
    words = sentence.split()
    max_length = len(max(words, key=len))
    return [word for word in words if len(word) == max_length]

print(longest_word("Python is an amazing programming language"))
# Output: "programming"
```

### Problem 6: String Compression

```python
def compress_string(s):
    """
    Compress string: 'aaabbcccc' → 'a3b2c4'
    """
    if not s:
        return ""
    
    compressed = []
    count = 1
    
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            compressed.append(s[i-1] + str(count))
            count = 1
    
    # Add last character
    compressed.append(s[-1] + str(count))
    
    result = ''.join(compressed)
    return result if len(result) < len(s) else s

print(compress_string("aaabbcccc"))  # "a3b2c4"
```

---

## Array/List Problems

### Problem 1: Find Smallest Element

```python
def find_smallest(arr):
    """Find smallest element in array"""
    if not arr:
        return None
    
    smallest = arr[0]
    for num in arr:
        if num < smallest:
            smallest = num
    return smallest

# Using built-in
def find_smallest_builtin(arr):
    return min(arr) if arr else None

print(find_smallest([64, 34, 25, 12, 22, 11, 90]))  # 11
```

### Problem 2: Count Above Average

```python
def count_above_average(scores):
    """Count scores above average"""
    if not scores:
        return 0
    
    average = sum(scores) / len(scores)
    return sum(1 for score in scores if score > average)

scores = [85, 90, 78, 92, 88, 76, 95]
print(count_above_average(scores))  # 4
```

### Problem 3: Remove Duplicates from List

```python
def remove_duplicates_list(arr):
    """Remove duplicates preserving order"""
    seen = set()
    result = []
    for item in arr:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

# For sorted array (in-place)
def remove_duplicates_sorted(arr):
    if not arr:
        return 0
    
    write_pos = 1
    for read_pos in range(1, len(arr)):
        if arr[read_pos] != arr[read_pos - 1]:
            arr[write_pos] = arr[read_pos]
            write_pos += 1
    
    return write_pos

arr = [1, 2, 2, 3, 4, 4, 5]
print(remove_duplicates_list(arr))  # [1, 2, 3, 4, 5]
```

### Problem 4: Rotate Array

```python
def rotate_array(arr, k):
    """Rotate array k positions to the right"""
    n = len(arr)
    k = k % n  # Handle k > n
    
    return arr[-k:] + arr[:-k]

# In-place rotation
def rotate_array_inplace(arr, k):
    n = len(arr)
    k = k % n
    
    # Reverse entire array
    arr.reverse()
    # Reverse first k elements
    arr[:k] = reversed(arr[:k])
    # Reverse remaining elements
    arr[k:] = reversed(arr[k:])
    
    return arr

print(rotate_array([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]
```

### Problem 5: Merge Two Sorted Arrays

```python
def merge_sorted_arrays(arr1, arr2):
    """Merge two sorted arrays"""
    result = []
    i = j = 0
    
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    
    # Add remaining elements
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    
    return result

arr1 = [1, 3, 5, 7]
arr2 = [2, 4, 6, 8]
print(merge_sorted_arrays(arr1, arr2))
# [1, 2, 3, 4, 5, 6, 7, 8]
```

### Problem 6: Find Second Largest

```python
def second_largest(arr):
    """Find second largest element"""
    if len(arr) < 2:
        return None
    
    first = second = float('-inf')
    
    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    
    return second if second != float('-inf') else None

print(second_largest([10, 5, 20, 8, 15]))  # 15
```

---

## Real-Life Scenarios

### Scenario 1: Calendar Display

```python
import calendar

def display_calendar(year, month):
    """Display calendar for given month and year"""
    print(calendar.month(year, month))

def is_leap_year(year):
    """Check if year is leap year"""
    return calendar.isleap(year)

def days_in_month(year, month):
    """Get number of days in month"""
    return calendar.monthrange(year, month)[1]

# Display calendar
display_calendar(2024, 11)

# Check leap year
print(f"2024 is leap year: {is_leap_year(2024)}")  # True

# Days in month
print(f"Days in Nov 2024: {days_in_month(2024, 11)}")  # 30
```

### Scenario 2: Fenced Matrix

```python
def print_fenced_matrix(matrix):
    """
    Print matrix with border
    * * * * *
    * 1 2 3 *
    * 4 5 6 *
    * 7 8 9 *
    * * * * *
    """
    rows = len(matrix)
    cols = len(matrix[0]) if rows > 0 else 0
    
    # Top border
    print("* " * (cols + 2))
    
    # Middle rows with side borders
    for row in matrix:
        print("* " + " ".join(map(str, row)) + " *")
    
    # Bottom border
    print("* " * (cols + 2))

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print_fenced_matrix(matrix)
```

### Scenario 3: Grade Calculator

```python
def calculate_grade(score):
    """Calculate letter grade from score"""
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

def student_report(students):
    """Generate student report"""
    for name, scores in students.items():
        average = sum(scores) / len(scores)
        grade = calculate_grade(average)
        print(f"{name}: Average = {average:.2f}, Grade = {grade}")

students = {
    'Alice': [85, 90, 92],
    'Bob': [78, 82, 80],
    'Charlie': [92, 95, 98]
}

student_report(students)
```

### Scenario 4: Shopping Cart

```python
class ShoppingCart:
    def __init__(self):
        self.items = {}
    
    def add_item(self, name, price, quantity=1):
        if name in self.items:
            self.items[name]['quantity'] += quantity
        else:
            self.items[name] = {'price': price, 'quantity': quantity}
    
    def remove_item(self, name):
        if name in self.items:
            del self.items[name]
    
    def update_quantity(self, name, quantity):
        if name in self.items:
            self.items[name]['quantity'] = quantity
    
    def get_total(self):
        return sum(item['price'] * item['quantity'] 
                  for item in self.items.values())
    
    def display_cart(self):
        print("\n=== Shopping Cart ===")
        for name, item in self.items.items():
            total = item['price'] * item['quantity']
            print(f"{name}: ${item['price']} × {item['quantity']} = ${total}")
        print(f"Total: ${self.get_total()}")

# Usage
cart = ShoppingCart()
cart.add_item("Apple", 1.50, 5)
cart.add_item("Banana", 0.75, 3)
cart.add_item("Orange", 2.00, 2)
cart.display_cart()
```

### Scenario 5: Bank Account System

```python
class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.__balance = balance
        self.transaction_history = []
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transaction_history.append(f"Deposit: +${amount}")
            return f"Deposited ${amount}. New balance: ${self.__balance}"
        return "Invalid amount"
    
    def withdraw(self, amount):
        if amount > self.__balance:
            return "Insufficient funds"
        if amount > 0:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawal: -${amount}")
            return f"Withdrew ${amount}. New balance: ${self.__balance}"
        return "Invalid amount"
    
    def get_balance(self):
        return self.__balance
    
    def display_statement(self):
        print(f"\n=== Account Statement ===")
        print(f"Account: {self.account_number}")
        print(f"Owner: {self.owner}")
        print(f"Balance: ${self.__balance}")
        print("\nTransaction History:")
        for transaction in self.transaction_history:
            print(f"  {transaction}")

# Usage
account = BankAccount("12345", "Alice", 1000)
print(account.deposit(500))
print(account.withdraw(200))
account.display_statement()
```

---

## Data Structure Problems

### Problem 1: Balanced Brackets

```python
def is_balanced_brackets(s):
    """Check if brackets are balanced"""
    stack = []
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in s:
        if char in pairs:  # Opening bracket
            stack.append(char)
        elif char in pairs.values():  # Closing bracket
            if not stack or pairs[stack.pop()] != char:
                return False
    
    return len(stack) == 0

print(is_balanced_brackets("()[]{}"))      # True
print(is_balanced_brackets("([{}])"))      # True
print(is_balanced_brackets("([)]"))        # False
print(is_balanced_brackets("((()))"))      # True
```

### Problem 2: Valid Parentheses

```python
def is_valid_parentheses(s):
    """Check if parentheses are valid"""
    count = 0
    for char in s:
        if char == '(':
            count += 1
        elif char == ')':
            count -= 1
            if count < 0:
                return False
    return count == 0

print(is_valid_parentheses("((()))"))   # True
print(is_valid_parentheses("(()()))"))  # True
print(is_valid_parentheses("(()))"))    # False
```

### Problem 3: Queue Implementation

```python
class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        """Add item to rear"""
        self.items.append(item)
    
    def dequeue(self):
        """Remove item from front"""
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def front(self):
        """Get front item"""
        if not self.is_empty():
            return self.items[0]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

# Usage
queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(queue.dequeue())  # 1
print(queue.front())    # 2
```

### Problem 4: Stack Implementation

```python
class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        """Add item to top"""
        self.items.append(item)
    
    def pop(self):
        """Remove item from top"""
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        """Get top item"""
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

# Usage
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print(stack.pop())   # 3
print(stack.peek())  # 2
```

---

## Algorithm Challenges

### Challenge 1: Two Sum

```python
def two_sum(nums, target):
    """Find two numbers that sum to target"""
    seen = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    
    return None

print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
```

### Challenge 2: Maximum Subarray Sum (Kadane's Algorithm)

```python
def max_subarray_sum(arr):
    """Find maximum sum of contiguous subarray"""
    max_sum = current_sum = arr[0]
    
    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum

print(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
```

### Challenge 3: Valid Sudoku

```python
def is_valid_sudoku(board):
    """Check if Sudoku board is valid"""
    # Check rows
    for row in board:
        if not is_valid_unit(row):
            return False
    
    # Check columns
    for col in zip(*board):
        if not is_valid_unit(col):
            return False
    
    # Check 3x3 boxes
    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            box = [board[x][y] 
                   for x in range(i, i+3) 
                   for y in range(j, j+3)]
            if not is_valid_unit(box):
                return False
    
    return True

def is_valid_unit(unit):
    """Check if unit (row/col/box) is valid"""
    unit = [x for x in unit if x != '.']
    return len(unit) == len(set(unit))
```

### Challenge 4: Longest Common Prefix

```python
def longest_common_prefix(strs):
    """Find longest common prefix among strings"""
    if not strs:
        return ""
    
    # Start with first string
    prefix = strs[0]
    
    for string in strs[1:]:
        # Reduce prefix until it matches
        while not string.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    
    return prefix

print(longest_common_prefix(["flower", "flow", "flight"]))  # "fl"
```

---

## Complete Mini-Projects

### Project 1: Student Management System

```python
class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.grades = {}
    
    def add_grade(self, subject, grade):
        self.grades[subject] = grade
    
    def get_average(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)
    
    def display(self):
        print(f"\nRoll No: {self.roll_no}")
        print(f"Name: {self.name}")
        print("Grades:")
        for subject, grade in self.grades.items():
            print(f"  {subject}: {grade}")
        print(f"Average: {self.get_average():.2f}")

class StudentManagementSystem:
    def __init__(self):
        self.students = {}
    
    def add_student(self, roll_no, name):
        if roll_no not in self.students:
            self.students[roll_no] = Student(roll_no, name)
            print(f"Student {name} added successfully")
        else:
            print("Student already exists")
    
    def add_grade(self, roll_no, subject, grade):
        if roll_no in self.students:
            self.students[roll_no].add_grade(subject, grade)
        else:
            print("Student not found")
    
    def display_student(self, roll_no):
        if roll_no in self.students:
            self.students[roll_no].display()
        else:
            print("Student not found")
    
    def display_all(self):
        for student in self.students.values():
            student.display()

# Usage
sms = StudentManagementSystem()
sms.add_student(101, "Alice")
sms.add_student(102, "Bob")
sms.add_grade(101, "Math", 90)
sms.add_grade(101, "Science", 85)
sms.display_student(101)
```

### Project 2: To-Do List Application

```python
class TodoList:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task):
        self.tasks.append({'task': task, 'completed': False})
        print(f"Added: {task}")
    
    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]['completed'] = True
            print(f"Completed: {self.tasks[index]['task']}")
        else:
            print("Invalid task number")
    
    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            print(f"Removed: {removed['task']}")
        else:
            print("Invalid task number")
    
    def display_tasks(self):
        if not self.tasks:
            print("No tasks")
            return
        
        print("\n=== To-Do List ===")
        for i, task in enumerate(self.tasks):
            status = "✓" if task['completed'] else "✗"
            print(f"{i+1}. [{status}] {task['task']}")

# Usage
todo = TodoList()
todo.add_task("Study Python")
todo.add_task("Complete assignment")
todo.add_task("Exercise")
todo.display_tasks()
todo.complete_task(0)
todo.display_tasks()
```

---

## Key Takeaways 🎯

1. **Practice regularly** - Consistency is key
2. **Understand the problem** before coding
3. **Test edge cases** - Empty input, single element, etc.
4. **Optimize after correctness** - First make it work, then make it fast
5. **Learn from solutions** - Understand different approaches
6. **Time yourself** - Build problem-solving speed

---

## Study Strategy

### Week-by-Week Practice Plan

**Week 1-2**: Basic Problems
- Pattern printing (30 mins/day)
- Mathematical problems (30 mins/day)

**Week 3-4**: Intermediate Problems
- String manipulation (45 mins/day)
- Array operations (45 mins/day)

**Week 5-6**: Advanced Topics
- Data structures (1 hour/day)
- Algorithm challenges (1 hour/day)

**Week 7-8**: Real Projects
- Build mini-projects (2 hours/day)
- Review and refine (1 hour/day)

---

**Congratulations! 🎉**

You've completed the Python for Data Science course materials. Keep practicing and building projects!

**Happy Coding! 🚀**
