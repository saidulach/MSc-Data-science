# 07 - Data Science Libraries (NumPy & Pandas) 📊

## Table of Contents
- [Introduction to NumPy](#introduction-to-numpy)
- [NumPy Arrays](#numpy-arrays)
- [Array Operations](#array-operations)
- [Introduction to Pandas](#introduction-to-pandas)
- [Pandas Series](#pandas-series)
- [Pandas DataFrame](#pandas-dataframe)
- [Data Analysis with Pandas](#data-analysis-with-pandas)
- [Practice Exercises](#practice-exercises)

---

## Introduction to NumPy

**NumPy** (Numerical Python) is the fundamental package for scientific computing in Python.

### Why NumPy?

✅ **Fast** - Operations implemented in C, much faster than Python lists  
✅ **Memory Efficient** - Stores data more efficiently  
✅ **Vectorization** - Perform operations on entire arrays  
✅ **Mathematical Functions** - Extensive library of math functions  

### Installation

```python
# Install NumPy
# pip install numpy

# Import NumPy
import numpy as np
```

---

## NumPy Arrays

### Creating Arrays

```python
import numpy as np

# From Python list
arr1 = np.array([1, 2, 3, 4, 5])
print(arr1)  # [1 2 3 4 5]
print(type(arr1))  # <class 'numpy.ndarray'>

# 2D array (matrix)
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print(arr2)
# [[1 2 3]
#  [4 5 6]]

# Array of zeros
zeros = np.zeros((3, 4))  # 3x4 array of zeros
print(zeros)

# Array of ones
ones = np.ones((2, 3))  # 2x3 array of ones
print(ones)

# Array with range of values
range_arr = np.arange(0, 10, 2)  # [0 2 4 6 8]
print(range_arr)

# Evenly spaced values
linspace = np.linspace(0, 1, 5)  # 5 values from 0 to 1
print(linspace)  # [0.   0.25 0.5  0.75 1.  ]

# Identity matrix
identity = np.eye(3)  # 3x3 identity matrix
print(identity)

# Random arrays
random_arr = np.random.rand(3, 4)  # Random values [0, 1)
random_int = np.random.randint(0, 10, size=(3, 3))  # Random integers
print(random_arr)
print(random_int)

# Empty array (uninitialized)
empty = np.empty((2, 2))
```

### Array Attributes

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.shape)      # (2, 3) - dimensions
print(arr.ndim)       # 2 - number of dimensions
print(arr.size)       # 6 - total elements
print(arr.dtype)      # dtype('int64') - data type
print(arr.itemsize)   # 8 - size in bytes per element
print(arr.nbytes)     # 48 - total bytes
```

### Array Indexing and Slicing

```python
arr = np.array([10, 20, 30, 40, 50])

# Indexing
print(arr[0])    # 10
print(arr[-1])   # 50

# Slicing
print(arr[1:4])  # [20 30 40]
print(arr[:3])   # [10 20 30]
print(arr[::2])  # [10 30 50]

# 2D array indexing
arr2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print(arr2d[0, 0])      # 1
print(arr2d[1, 2])      # 6
print(arr2d[0])         # [1 2 3] - first row
print(arr2d[:, 0])      # [1 4 7] - first column
print(arr2d[0:2, 1:3])  # [[2 3] [5 6]] - subarray
```

### Boolean Indexing

```python
arr = np.array([1, 2, 3, 4, 5, 6])

# Boolean mask
mask = arr > 3
print(mask)  # [False False False  True  True  True]

# Filter array
filtered = arr[arr > 3]
print(filtered)  # [4 5 6]

# Multiple conditions
filtered = arr[(arr > 2) & (arr < 6)]
print(filtered)  # [3 4 5]
```

---

## Array Operations

### Arithmetic Operations

```python
arr = np.array([1, 2, 3, 4, 5])

# Element-wise operations
print(arr + 5)   # [ 6  7  8  9 10]
print(arr - 2)   # [-1  0  1  2  3]
print(arr * 2)   # [ 2  4  6  8 10]
print(arr / 2)   # [0.5 1.  1.5 2.  2.5]
print(arr ** 2)  # [ 1  4  9 16 25]

# Array operations
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print(arr1 + arr2)  # [5 7 9]
print(arr1 * arr2)  # [ 4 10 18]
```

### Mathematical Functions

```python
arr = np.array([1, 4, 9, 16, 25])

print(np.sqrt(arr))         # [1. 2. 3. 4. 5.]
print(np.exp(arr))          # Exponential
print(np.log(arr))          # Natural log
print(np.sin(arr))          # Sine
print(np.cos(arr))          # Cosine

# Statistical functions
arr = np.array([1, 2, 3, 4, 5])
print(np.sum(arr))          # 15
print(np.mean(arr))         # 3.0
print(np.median(arr))       # 3.0
print(np.std(arr))          # Standard deviation
print(np.var(arr))          # Variance
print(np.min(arr))          # 1
print(np.max(arr))          # 5
print(np.argmin(arr))       # 0 - index of min
print(np.argmax(arr))       # 4 - index of max
```

### Array Manipulation

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

# Reshape
reshaped = arr.reshape(3, 2)
print(reshaped)
# [[1 2]
#  [3 4]
#  [5 6]]

# Flatten
flattened = arr.flatten()
print(flattened)  # [1 2 3 4 5 6]

# Transpose
transposed = arr.T
print(transposed)
# [[1 4]
#  [2 5]
#  [3 6]]

# Concatenate
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])

# Vertical stack
vstack = np.vstack((arr1, arr2))
print(vstack)
# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]

# Horizontal stack
hstack = np.hstack((arr1, arr2))
print(hstack)
# [[1 2 5 6]
#  [3 4 7 8]]

# Split array
arr = np.array([1, 2, 3, 4, 5, 6])
split = np.split(arr, 3)  # Split into 3 parts
print(split)  # [array([1, 2]), array([3, 4]), array([5, 6])]
```

### Broadcasting

```python
# Broadcasting: operations between arrays of different shapes

# Scalar broadcasting
arr = np.array([[1, 2, 3], [4, 5, 6]])
result = arr + 10
print(result)
# [[11 12 13]
#  [14 15 16]]

# 1D array broadcasting
arr = np.array([[1, 2, 3], [4, 5, 6]])
vec = np.array([10, 20, 30])
result = arr + vec
print(result)
# [[11 22 33]
#  [14 25 36]]
```

---

## Introduction to Pandas

**Pandas** is a powerful data manipulation and analysis library.

### Why Pandas?

✅ **DataFrame** - 2D labeled data structure (like Excel/SQL table)  
✅ **Data Cleaning** - Handle missing data, duplicates  
✅ **Data Analysis** - Grouping, aggregation, filtering  
✅ **File I/O** - Read/write CSV, Excel, JSON, SQL  

### Installation

```python
# Install Pandas
# pip install pandas

# Import Pandas
import pandas as pd
```

---

## Pandas Series

**Series** is a 1D labeled array.

### Creating Series

```python
import pandas as pd

# From list
s1 = pd.Series([10, 20, 30, 40, 50])
print(s1)
# 0    10
# 1    20
# 2    30
# 3    40
# 4    50
# dtype: int64

# With custom index
s2 = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s2)
# a    10
# b    20
# c    30
# dtype: int64

# From dictionary
data = {'a': 10, 'b': 20, 'c': 30}
s3 = pd.Series(data)
print(s3)

# From NumPy array
arr = np.array([1, 2, 3, 4, 5])
s4 = pd.Series(arr)
```

### Series Operations

```python
s = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])

# Indexing
print(s['a'])       # 10
print(s[0])         # 10
print(s[['a', 'c']])  # Multiple values

# Slicing
print(s['a':'c'])   # a to c (inclusive)
print(s[:3])        # First 3 elements

# Arithmetic operations
print(s + 5)        # Add 5 to all
print(s * 2)        # Multiply by 2

# Boolean indexing
print(s[s > 25])    # Values greater than 25

# Attributes
print(s.values)     # Array of values
print(s.index)      # Index
print(s.size)       # Number of elements
```

---

## Pandas DataFrame

**DataFrame** is a 2D labeled data structure (table).

### Creating DataFrame

```python
import pandas as pd

# From dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 28],
    'City': ['NYC', 'LA', 'Chicago', 'Houston'],
    'Salary': [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)
print(df)
#       Name  Age     City  Salary
# 0    Alice   25      NYC   50000
# 1      Bob   30       LA   60000
# 2  Charlie   35  Chicago   70000
# 3    David   28  Houston   55000

# From list of lists
data = [
    ['Alice', 25, 'NYC'],
    ['Bob', 30, 'LA'],
    ['Charlie', 35, 'Chicago']
]
df = pd.DataFrame(data, columns=['Name', 'Age', 'City'])

# From NumPy array
arr = np.array([[1, 2, 3], [4, 5, 6]])
df = pd.DataFrame(arr, columns=['A', 'B', 'C'])

# From CSV file
df = pd.read_csv('data.csv')

# From Excel file
df = pd.read_excel('data.xlsx')

# From JSON
df = pd.read_json('data.json')
```

### DataFrame Basics

```python
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 28],
    'Salary': [50000, 60000, 70000, 55000]
})

# View data
print(df.head())        # First 5 rows
print(df.tail(3))       # Last 3 rows
print(df.shape)         # (4, 3) - rows, columns
print(df.columns)       # Column names
print(df.index)         # Row index
print(df.dtypes)        # Data types
print(df.info())        # Summary
print(df.describe())    # Statistics

# Select column
print(df['Name'])       # Single column (Series)
print(df[['Name', 'Age']])  # Multiple columns (DataFrame)

# Select rows by index
print(df.iloc[0])       # First row
print(df.iloc[0:2])     # First 2 rows
print(df.iloc[:, 0])    # First column

# Select by label
df = df.set_index('Name')
print(df.loc['Alice'])  # Row with label 'Alice'

# Select specific cells
print(df.at['Alice', 'Age'])  # 25
print(df.iat[0, 0])          # First cell
```

### Adding/Removing Columns

```python
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'Salary': [50000, 60000, 70000]
})

# Add column
df['City'] = ['NYC', 'LA', 'Chicago']
df['Bonus'] = df['Salary'] * 0.1

# Remove column
df = df.drop('Bonus', axis=1)  # axis=1 for columns
# Or
df = df.drop(columns=['Bonus'])

# Add row
new_row = {'Name': 'David', 'Age': 28, 'Salary': 55000, 'City': 'Houston'}
df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

# Remove row
df = df.drop(0)  # Remove first row
```

---

## Data Analysis with Pandas

### Filtering Data

```python
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 28],
    'Salary': [50000, 60000, 70000, 55000],
    'City': ['NYC', 'LA', 'Chicago', 'Houston']
})

# Filter by condition
high_earners = df[df['Salary'] > 55000]
print(high_earners)

# Multiple conditions
filtered = df[(df['Age'] > 25) & (df['Salary'] < 65000)]
print(filtered)

# Filter by city
nyc_employees = df[df['City'] == 'NYC']
print(nyc_employees)

# Query method
filtered = df.query('Age > 25 and Salary < 65000')
print(filtered)
```

### Sorting

```python
# Sort by column
sorted_df = df.sort_values('Age')
print(sorted_df)

# Sort descending
sorted_df = df.sort_values('Salary', ascending=False)
print(sorted_df)

# Sort by multiple columns
sorted_df = df.sort_values(['City', 'Age'])
print(sorted_df)
```

### Grouping and Aggregation

```python
df = pd.DataFrame({
    'Department': ['IT', 'HR', 'IT', 'HR', 'IT', 'HR'],
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank'],
    'Salary': [50000, 45000, 55000, 48000, 52000, 47000]
})

# Group by department
grouped = df.groupby('Department')

# Aggregate functions
print(grouped['Salary'].mean())     # Average salary
print(grouped['Salary'].sum())      # Total salary
print(grouped['Salary'].count())    # Count
print(grouped['Salary'].max())      # Maximum
print(grouped['Salary'].min())      # Minimum

# Multiple aggregations
agg_result = grouped.agg({
    'Salary': ['mean', 'sum', 'count']
})
print(agg_result)
```

### Handling Missing Data

```python
df = pd.DataFrame({
    'A': [1, 2, None, 4],
    'B': [5, None, 7, 8],
    'C': [9, 10, 11, 12]
})

# Check for missing values
print(df.isnull())
print(df.isnull().sum())  # Count per column

# Drop missing values
df_dropped = df.dropna()  # Drop rows with any NaN

# Fill missing values
df_filled = df.fillna(0)  # Fill with 0
df_filled = df.fillna(df.mean())  # Fill with mean

# Forward fill
df_ffill = df.fillna(method='ffill')

# Backward fill
df_bfill = df.fillna(method='bfill')
```

### Data Transformation

```python
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Score': [85, 90, 78]
})

# Apply function to column
df['Grade'] = df['Score'].apply(lambda x: 'A' if x >= 90 else 'B' if x >= 80 else 'C')

# Apply to entire DataFrame
df_squared = df[['Score']].apply(lambda x: x ** 2)

# Map values
grade_map = {85: 'B', 90: 'A', 78: 'C'}
df['Grade'] = df['Score'].map(grade_map)
```

### Merging DataFrames

```python
# Sample data
df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie']
})

df2 = pd.DataFrame({
    'ID': [1, 2, 4],
    'Salary': [50000, 60000, 55000]
})

# Inner join
merged = pd.merge(df1, df2, on='ID', how='inner')
print(merged)

# Left join
merged = pd.merge(df1, df2, on='ID', how='left')

# Concatenate
combined = pd.concat([df1, df2], axis=0)  # Vertical
combined = pd.concat([df1, df2], axis=1)  # Horizontal
```

### Pivot Tables

```python
df = pd.DataFrame({
    'Date': ['2024-01', '2024-01', '2024-02', '2024-02'],
    'Product': ['A', 'B', 'A', 'B'],
    'Sales': [100, 150, 120, 180]
})

pivot = df.pivot_table(
    values='Sales',
    index='Date',
    columns='Product',
    aggfunc='sum'
)
print(pivot)
```

---

## Practice Exercises

### Exercise 1: NumPy Array Operations

```python
import numpy as np

# Create array of 1 to 20
arr = np.arange(1, 21)

# Reshape to 4x5
arr = arr.reshape(4, 5)

# Get all elements > 10
filtered = arr[arr > 10]

# Calculate statistics
print(f"Mean: {np.mean(arr)}")
print(f"Std: {np.std(arr)}")
print(f"Max: {np.max(arr)}")
```

### Exercise 2: Sales Data Analysis

```python
import pandas as pd

# Sample sales data
sales_data = {
    'Product': ['A', 'B', 'A', 'C', 'B', 'A', 'C'],
    'Region': ['East', 'East', 'West', 'East', 'West', 'East', 'West'],
    'Sales': [100, 150, 120, 200, 180, 90, 210],
    'Profit': [20, 30, 25, 40, 35, 18, 42]
}

df = pd.DataFrame(sales_data)

# Total sales by product
product_sales = df.groupby('Product')['Sales'].sum()
print(product_sales)

# Average profit by region
region_profit = df.groupby('Region')['Profit'].mean()
print(region_profit)

# Best selling product
best_product = product_sales.idxmax()
print(f"Best product: {best_product}")
```

### Exercise 3: Data Cleaning

```python
# Sample messy data
data = {
    'Name': ['Alice', 'Bob', None, 'David', 'Eve'],
    'Age': [25, None, 35, 28, 30],
    'Salary': [50000, 60000, 70000, None, 55000]
}

df = pd.DataFrame(data)

# Remove rows with missing names
df = df.dropna(subset=['Name'])

# Fill missing ages with mean
df['Age'].fillna(df['Age'].mean(), inplace=True)

# Fill missing salary with median
df['Salary'].fillna(df['Salary'].median(), inplace=True)

print(df)
```

---

## Key Takeaways 🎯

1. **NumPy** for numerical computations and arrays
2. **Pandas** for data manipulation and analysis
3. **Series** is 1D, **DataFrame** is 2D
4. Use **groupby** for aggregations
5. Handle **missing data** appropriately
6. **Vectorized operations** are faster than loops

---

## Next Steps

Master NumPy and Pandas, then move to **[08-Algorithms-and-Complexity.md](./08-Algorithms-and-Complexity.md)** for algorithms!

---

**Happy Learning! 🚀**
