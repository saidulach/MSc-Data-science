# 08 - Algorithms & Complexity ⚡

## Table of Contents
- [Time Complexity (Big O)](#time-complexity-big-o)
- [Space Complexity](#space-complexity)
- [Searching Algorithms](#searching-algorithms)
- [Sorting Algorithms](#sorting-algorithms)
- [Two Pointers Technique](#two-pointers-technique)
- [Recursion](#recursion)
- [Practice Exercises](#practice-exercises)

---

## Time Complexity (Big O)

**Time complexity** measures how runtime grows with input size.

### Common Complexities (Best to Worst)

| Complexity | Name | Example |
|-----------|------|---------|
| **O(1)** | Constant | Array access, hash lookup |
| **O(log n)** | Logarithmic | Binary search |
| **O(n)** | Linear | Linear search, iteration |
| **O(n log n)** | Linearithmic | Merge sort, quick sort |
| **O(n²)** | Quadratic | Bubble sort, nested loops |
| **O(n³)** | Cubic | Triple nested loops |
| **O(2ⁿ)** | Exponential | Fibonacci (naive recursion) |
| **O(n!)** | Factorial | Permutations |

### Big O Examples

```python
# O(1) - Constant time
def get_first_element(arr):
    return arr[0]  # Always one operation

# O(n) - Linear time
def find_max(arr):
    max_val = arr[0]
    for num in arr:  # n iterations
        if num > max_val:
            max_val = num
    return max_val

# O(n²) - Quadratic time
def has_duplicates(arr):
    for i in range(len(arr)):      # n iterations
        for j in range(len(arr)):  # n iterations
            if i != j and arr[i] == arr[j]:
                return True
    return False

# O(log n) - Logarithmic time
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# O(n log n) - Linearithmic time
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])   # log n divisions
    right = merge_sort(arr[mid:])
    return merge(left, right)      # n merges
```

### Analyzing Complexity

```python
# Example 1: Simple loop - O(n)
def sum_array(arr):
    total = 0
    for num in arr:  # n iterations
        total += num
    return total

# Example 2: Nested loops - O(n²)
def print_pairs(arr):
    for i in arr:     # n iterations
        for j in arr:  # n iterations
            print(i, j)

# Example 3: Multiple non-nested loops - O(n + m) = O(n)
def process_arrays(arr1, arr2):
    for item in arr1:  # n iterations
        print(item)
    for item in arr2:  # m iterations
        print(item)

# Example 4: Loop with halving - O(log n)
def count_halvings(n):
    count = 0
    while n > 1:
        n = n // 2  # Halving each time
        count += 1
    return count

# Example 5: Recursive Fibonacci - O(2ⁿ)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)  # 2 recursive calls
```

---

## Space Complexity

**Space complexity** measures memory usage growth.

```python
# O(1) - Constant space
def sum_array(arr):
    total = 0  # Single variable
    for num in arr:
        total += num
    return total

# O(n) - Linear space
def duplicate_array(arr):
    new_arr = []
    for item in arr:
        new_arr.append(item)  # Creates n-size array
    return new_arr

# O(n) - Recursive call stack
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)  # n recursive calls on stack

# O(n²) - 2D array
def create_matrix(n):
    matrix = [[0] * n for _ in range(n)]  # n × n matrix
    return matrix
```

---

## Searching Algorithms

### Linear Search

**O(n)** time, **O(1)** space

```python
def linear_search(arr, target):
    """Search for target in unsorted array"""
    for i, value in enumerate(arr):
        if value == target:
            return i  # Return index
    return -1  # Not found

# Example
arr = [64, 34, 25, 12, 22, 11, 90]
index = linear_search(arr, 22)
print(f"Found at index: {index}")  # Found at index: 4
```

### Binary Search

**O(log n)** time, **O(1)** space (iterative)

```python
def binary_search(arr, target):
    """Search in sorted array using binary search"""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

# Example
arr = [11, 12, 22, 25, 34, 64, 90]  # Must be sorted!
index = binary_search(arr, 25)
print(f"Found at index: {index}")  # Found at index: 3
```

### Binary Search (Recursive)

**O(log n)** time, **O(log n)** space (call stack)

```python
def binary_search_recursive(arr, target, left, right):
    """Recursive binary search"""
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

# Example
arr = [11, 12, 22, 25, 34, 64, 90]
index = binary_search_recursive(arr, 64, 0, len(arr) - 1)
print(f"Found at index: {index}")
```

---

## Sorting Algorithms

### Bubble Sort

**O(n²)** time, **O(1)** space

```python
def bubble_sort(arr):
    """Sort array using bubble sort"""
    n = len(arr)
    
    for i in range(n):
        # Flag to optimize (stop if no swaps)
        swapped = False
        
        # Last i elements are already sorted
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        if not swapped:
            break
    
    return arr

# Example
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = bubble_sort(arr.copy())
print(sorted_arr)  # [11, 12, 22, 25, 34, 64, 90]
```

### Selection Sort

**O(n²)** time, **O(1)** space

```python
def selection_sort(arr):
    """Sort array using selection sort"""
    n = len(arr)
    
    for i in range(n):
        # Find minimum in unsorted portion
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # Swap minimum with first unsorted element
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    return arr

# Example
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = selection_sort(arr.copy())
print(sorted_arr)
```

### Insertion Sort

**O(n²)** time, **O(1)** space

```python
def insertion_sort(arr):
    """Sort array using insertion sort"""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Move elements greater than key one position ahead
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    
    return arr

# Example
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = insertion_sort(arr.copy())
print(sorted_arr)
```

### Merge Sort

**O(n log n)** time, **O(n)** space

```python
def merge_sort(arr):
    """Sort array using merge sort"""
    if len(arr) <= 1:
        return arr
    
    # Divide
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Conquer
    return merge(left, right)

def merge(left, right):
    """Merge two sorted arrays"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

# Example
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = merge_sort(arr)
print(sorted_arr)
```

### Quick Sort

**O(n log n)** average, **O(n²)** worst, **O(log n)** space

```python
def quick_sort(arr, low, high):
    """Sort array using quick sort"""
    if low < high:
        # Partition and get pivot index
        pi = partition(arr, low, high)
        
        # Recursively sort before and after partition
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)
    
    return arr

def partition(arr, low, high):
    """Partition array around pivot"""
    pivot = arr[high]  # Choose last element as pivot
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

# Example
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = quick_sort(arr.copy(), 0, len(arr) - 1)
print(sorted_arr)
```

### Sorting Comparison

| Algorithm | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No |

---

## Two Pointers Technique

Efficient technique for array/string problems.

### Example 1: Two Sum (Sorted Array)

```python
def two_sum_sorted(arr, target):
    """Find two numbers that sum to target"""
    left, right = 0, len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return None

# Example
arr = [2, 7, 11, 15]
result = two_sum_sorted(arr, 9)
print(result)  # [0, 1] (2 + 7 = 9)
```

### Example 2: Remove Duplicates

```python
def remove_duplicates(arr):
    """Remove duplicates from sorted array in-place"""
    if not arr:
        return 0
    
    write_pos = 1
    
    for read_pos in range(1, len(arr)):
        if arr[read_pos] != arr[read_pos - 1]:
            arr[write_pos] = arr[read_pos]
            write_pos += 1
    
    return write_pos  # New length

# Example
arr = [1, 1, 2, 2, 3, 4, 4, 5]
length = remove_duplicates(arr)
print(arr[:length])  # [1, 2, 3, 4, 5]
```

### Example 3: Reverse String

```python
def reverse_string(s):
    """Reverse string in-place using two pointers"""
    s = list(s)  # Convert to list (strings are immutable)
    left, right = 0, len(s) - 1
    
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    
    return ''.join(s)

# Example
result = reverse_string("hello")
print(result)  # "olleh"
```

### Example 4: Palindrome Check

```python
def is_palindrome(s):
    """Check if string is palindrome"""
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    
    return True

# Example
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
```

### Example 5: Container With Most Water

```python
def max_area(heights):
    """Find maximum water container area"""
    left, right = 0, len(heights) - 1
    max_area = 0
    
    while left < right:
        # Calculate current area
        width = right - left
        height = min(heights[left], heights[right])
        area = width * height
        max_area = max(max_area, area)
        
        # Move pointer with smaller height
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    
    return max_area

# Example
heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
print(max_area(heights))  # 49
```

---

## Recursion

Function calling itself to solve smaller subproblems.

### Basic Recursion

```python
# Factorial
def factorial(n):
    """Calculate n! using recursion"""
    # Base case
    if n == 0 or n == 1:
        return 1
    # Recursive case
    return n * factorial(n - 1)

print(factorial(5))  # 120

# Fibonacci
def fibonacci(n):
    """Calculate nth Fibonacci number"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(6))  # 8

# Sum of array
def sum_array(arr):
    """Sum array elements using recursion"""
    if len(arr) == 0:
        return 0
    return arr[0] + sum_array(arr[1:])

print(sum_array([1, 2, 3, 4, 5]))  # 15
```

### Optimized Fibonacci (Memoization)

```python
def fibonacci_memo(n, memo={}):
    """Fibonacci with memoization - O(n)"""
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]

print(fibonacci_memo(50))  # Fast!

# Using functools
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_cached(n):
    if n <= 1:
        return n
    return fibonacci_cached(n - 1) + fibonacci_cached(n - 2)

print(fibonacci_cached(50))
```

### Tower of Hanoi

```python
def tower_of_hanoi(n, source, destination, auxiliary):
    """Solve Tower of Hanoi puzzle"""
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    
    tower_of_hanoi(n - 1, source, auxiliary, destination)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, destination, source)

# Example
tower_of_hanoi(3, 'A', 'C', 'B')
```

### Binary Search (Recursive)

```python
def binary_search_recursive(arr, target, left, right):
    """Recursive binary search"""
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)
```

### Power Function

```python
def power(base, exp):
    """Calculate base^exp using recursion"""
    if exp == 0:
        return 1
    if exp == 1:
        return base
    
    # Optimize: divide and conquer
    half = power(base, exp // 2)
    
    if exp % 2 == 0:
        return half * half
    else:
        return base * half * half

print(power(2, 10))  # 1024
```

---

## Practice Exercises

### Exercise 1: Find Smallest Element

```python
def find_smallest(arr):
    """Find smallest element - O(n)"""
    smallest = arr[0]
    for num in arr:
        if num < smallest:
            smallest = num
    return smallest

arr = [64, 34, 25, 12, 22, 11, 90]
print(find_smallest(arr))  # 11
```

### Exercise 2: Count Above Average

```python
def count_above_average(scores):
    """Count students scoring above average"""
    average = sum(scores) / len(scores)
    count = sum(1 for score in scores if score > average)
    return count

scores = [85, 90, 78, 92, 88, 76, 95]
print(count_above_average(scores))
```

### Exercise 3: Reverse Words

```python
def reverse_words(sentence):
    """Reverse words in sentence"""
    words = sentence.split()
    return ' '.join(reversed(words))

# Or
def reverse_words_manual(sentence):
    words = sentence.split()
    left, right = 0, len(words) - 1
    while left < right:
        words[left], words[right] = words[right], words[left]
        left += 1
        right -= 1
    return ' '.join(words)

print(reverse_words("Hello World Python"))
# Output: "Python World Hello"
```

### Exercise 4: Check Anagrams

```python
def are_anagrams(str1, str2):
    """Check if two strings are anagrams"""
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    # Method 1: Sort and compare
    return sorted(str1) == sorted(str2)

    # Method 2: Count characters
    # return Counter(str1) == Counter(str2)

print(are_anagrams("listen", "silent"))  # True
print(are_anagrams("hello", "world"))    # False
```

### Exercise 5: Balanced Brackets

```python
def is_balanced(s):
    """Check if brackets are balanced"""
    stack = []
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in s:
        if char in pairs:
            stack.append(char)
        elif char in pairs.values():
            if not stack or pairs[stack.pop()] != char:
                return False
    
    return len(stack) == 0

print(is_balanced("()[]{}"))      # True
print(is_balanced("([{}])"))      # True
print(is_balanced("([)]"))        # False
```

---

## Key Takeaways 🎯

1. **Big O** measures algorithm efficiency
2. **O(n log n)** is optimal for comparison sorts
3. **Binary search** requires sorted data
4. **Two pointers** optimize many array problems
5. **Recursion** simplifies complex problems
6. **Memoization** optimizes recursive solutions

---

## Next Steps

Master algorithms and complete your journey with **[09-Practice-Problems.md](./09-Practice-Problems.md)**!

---

**Happy Coding! 🚀**
