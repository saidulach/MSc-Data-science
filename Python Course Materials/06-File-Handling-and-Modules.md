# 06 - File Handling & Modules 📁

## Table of Contents
- [File Operations](#file-operations)
- [Reading Files](#reading-files)
- [Writing Files](#writing-files)
- [Working with CSV](#working-with-csv)
- [Working with JSON](#working-with-json)
- [Modules and Packages](#modules-and-packages)
- [Real-Life Scenarios](#real-life-scenarios)
- [Practice Exercises](#practice-exercises)

---

## File Operations

### Opening Files

```python
# Basic syntax
file = open('filename.txt', 'mode')

# Modes:
# 'r'  - Read (default)
# 'w'  - Write (overwrites existing file)
# 'a'  - Append (adds to end of file)
# 'x'  - Exclusive creation (fails if file exists)
# 'b'  - Binary mode
# 't'  - Text mode (default)
# '+'  - Update (read and write)

# Always close files
file.close()

# Better: Use context manager
with open('filename.txt', 'r') as file:
    content = file.read()
# File automatically closed
```

---

## Reading Files

### Read Entire File

```python
# Method 1: read()
with open('data.txt', 'r') as file:
    content = file.read()
    print(content)

# Method 2: readlines() - returns list of lines
with open('data.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        print(line.strip())  # Remove newline characters

# Method 3: readline() - read one line at a time
with open('data.txt', 'r') as file:
    line = file.readline()
    while line:
        print(line.strip())
        line = file.readline()

# Method 4: Iterate (memory efficient)
with open('data.txt', 'r') as file:
    for line in file:
        print(line.strip())
```

### Reading with Error Handling

```python
try:
    with open('data.txt', 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("No permission to read file")
except Exception as e:
    print(f"An error occurred: {e}")
```

### Check if File Exists

```python
import os

if os.path.exists('data.txt'):
    print("File exists")
else:
    print("File does not exist")

# Check if it's a file or directory
print(os.path.isfile('data.txt'))  # True if file
print(os.path.isdir('folder'))     # True if directory
```

---

## Writing Files

### Write to File

```python
# Write (overwrites existing content)
with open('output.txt', 'w') as file:
    file.write("Hello, World!\n")
    file.write("Python is awesome!\n")

# Write multiple lines
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open('output.txt', 'w') as file:
    file.writelines(lines)

# Append to file
with open('output.txt', 'a') as file:
    file.write("Appended line\n")
```

### Create File if Not Exists

```python
# 'x' mode - creates new file, fails if exists
try:
    with open('newfile.txt', 'x') as file:
        file.write("New file created")
except FileExistsError:
    print("File already exists")

# Create file if not exists, else append
import os
if not os.path.exists('logfile.txt'):
    with open('logfile.txt', 'w') as file:
        file.write("Log started\n")
else:
    with open('logfile.txt', 'a') as file:
        file.write("New log entry\n")
```

### Copy File

```python
import shutil

# Copy file
shutil.copy('source.txt', 'destination.txt')

# Copy with metadata
shutil.copy2('source.txt', 'destination.txt')

# Manual copy
with open('source.txt', 'r') as source:
    with open('destination.txt', 'w') as dest:
        dest.write(source.read())
```

### Delete File

```python
import os

if os.path.exists('unwanted.txt'):
    os.remove('unwanted.txt')
    print("File deleted")
else:
    print("File does not exist")
```

---

## Working with CSV

### Reading CSV

```python
import csv

# Method 1: Using csv.reader
with open('data.csv', 'r') as file:
    csv_reader = csv.reader(file)
    
    # Skip header
    header = next(csv_reader)
    print(header)
    
    for row in csv_reader:
        print(row)  # Each row is a list

# Method 2: Using csv.DictReader
with open('data.csv', 'r') as file:
    csv_reader = csv.DictReader(file)
    
    for row in csv_reader:
        print(row)  # Each row is a dictionary
        print(row['column_name'])

# Example CSV content:
# name,age,city
# Alice,25,NYC
# Bob,30,LA

with open('students.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"{row['name']} is {row['age']} years old")
```

### Writing CSV

```python
import csv

# Method 1: Using csv.writer
data = [
    ['Name', 'Age', 'City'],
    ['Alice', 25, 'NYC'],
    ['Bob', 30, 'LA'],
    ['Charlie', 35, 'Chicago']
]

with open('output.csv', 'w', newline='') as file:
    csv_writer = csv.writer(file)
    csv_writer.writerows(data)

# Method 2: Using csv.DictWriter
data = [
    {'name': 'Alice', 'age': 25, 'city': 'NYC'},
    {'name': 'Bob', 'age': 30, 'city': 'LA'},
    {'name': 'Charlie', 'age': 35, 'city': 'Chicago'}
]

with open('output.csv', 'w', newline='') as file:
    fieldnames = ['name', 'age', 'city']
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    
    writer.writeheader()
    writer.writerows(data)
```

### Process CSV Data

```python
import csv

# Calculate average age
total_age = 0
count = 0

with open('students.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        total_age += int(row['age'])
        count += 1

average_age = total_age / count
print(f"Average age: {average_age}")

# Filter and save
with open('students.csv', 'r') as infile:
    with open('seniors.csv', 'w', newline='') as outfile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for row in reader:
            if int(row['age']) >= 30:
                writer.writerow(row)
```

---

## Working with JSON

### Reading JSON

```python
import json

# Read JSON file
with open('data.json', 'r') as file:
    data = json.load(file)
    print(data)
    print(type(data))  # dict or list

# Parse JSON string
json_string = '{"name": "Alice", "age": 25, "city": "NYC"}'
data = json.loads(json_string)
print(data['name'])  # Alice

# Example JSON file:
# {
#     "name": "Alice",
#     "age": 25,
#     "scores": [85, 90, 92]
# }

with open('student.json', 'r') as file:
    student = json.load(file)
    print(f"Name: {student['name']}")
    print(f"Average: {sum(student['scores']) / len(student['scores'])}")
```

### Writing JSON

```python
import json

# Write to JSON file
data = {
    "name": "Alice",
    "age": 25,
    "city": "NYC",
    "scores": [85, 90, 92]
}

with open('output.json', 'w') as file:
    json.dump(data, file, indent=4)

# Convert to JSON string
json_string = json.dumps(data, indent=2)
print(json_string)

# Pretty print
print(json.dumps(data, indent=4, sort_keys=True))
```

### Working with Complex JSON

```python
import json

# Nested JSON
data = {
    "students": [
        {
            "name": "Alice",
            "age": 25,
            "grades": {"math": 90, "science": 85}
        },
        {
            "name": "Bob",
            "age": 23,
            "grades": {"math": 85, "science": 88}
        }
    ]
}

# Save to file
with open('students.json', 'w') as file:
    json.dump(data, file, indent=4)

# Read and process
with open('students.json', 'r') as file:
    data = json.load(file)
    
    for student in data['students']:
        name = student['name']
        avg_grade = sum(student['grades'].values()) / len(student['grades'])
        print(f"{name}: {avg_grade:.2f}")
```

---

## Modules and Packages

### Creating a Module

```python
# mymodule.py
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

PI = 3.14159

class Calculator:
    @staticmethod
    def multiply(a, b):
        return a * b
```

### Importing Modules

```python
# Import entire module
import mymodule
print(mymodule.greet("Alice"))
print(mymodule.add(5, 3))

# Import specific items
from mymodule import greet, add
print(greet("Bob"))
print(add(10, 20))

# Import with alias
import mymodule as mm
print(mm.PI)

# Import all (not recommended)
from mymodule import *
```

### Built-in Modules

```python
# Math module
import math
print(math.sqrt(16))      # 4.0
print(math.pi)            # 3.14159...
print(math.factorial(5))  # 120

# Random module
import random
print(random.randint(1, 10))        # Random integer
print(random.choice(['a', 'b', 'c']))  # Random choice
print(random.random())              # Random float [0, 1)

# Datetime module
from datetime import datetime, date, timedelta

now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))

today = date.today()
tomorrow = today + timedelta(days=1)
print(f"Tomorrow: {tomorrow}")

# OS module
import os
print(os.getcwd())           # Current directory
print(os.listdir('.'))       # List files
os.makedirs('newfolder', exist_ok=True)
```

### Creating Packages

```
mypackage/
    __init__.py
    module1.py
    module2.py
    subpackage/
        __init__.py
        module3.py
```

```python
# __init__.py
from .module1 import function1
from .module2 import function2

# Usage
import mypackage
mypackage.function1()

# Or
from mypackage import function1, function2
```

---

## Real-Life Scenarios

### Scenario 1: Word Counter

```python
def count_words(filename):
    """Count word frequency in a file"""
    word_count = {}
    
    try:
        with open(filename, 'r') as file:
            for line in file:
                words = line.lower().split()
                for word in words:
                    # Remove punctuation
                    word = word.strip('.,!?;:"')
                    word_count[word] = word_count.get(word, 0) + 1
        
        # Sort by frequency
        sorted_words = sorted(word_count.items(), 
                            key=lambda x: x[1], 
                            reverse=True)
        return sorted_words[:10]  # Top 10
    
    except FileNotFoundError:
        return "File not found"

# Usage
top_words = count_words('document.txt')
for word, count in top_words:
    print(f"{word}: {count}")
```

### Scenario 2: Log File Analyzer

```python
import re
from datetime import datetime

def analyze_log(filename):
    """Analyze web server log file"""
    errors = 0
    requests = 0
    ip_addresses = set()
    
    with open(filename, 'r') as file:
        for line in file:
            requests += 1
            
            # Check for errors (4xx, 5xx)
            if re.search(r' [45]\d\d ', line):
                errors += 1
            
            # Extract IP address
            ip = re.search(r'^\d+\.\d+\.\d+\.\d+', line)
            if ip:
                ip_addresses.add(ip.group())
    
    return {
        'total_requests': requests,
        'errors': errors,
        'unique_ips': len(ip_addresses),
        'error_rate': (errors / requests * 100) if requests > 0 else 0
    }

# Usage
stats = analyze_log('access.log')
print(f"Total Requests: {stats['total_requests']}")
print(f"Errors: {stats['errors']}")
print(f"Error Rate: {stats['error_rate']:.2f}%")
```

### Scenario 3: CSV to JSON Converter

```python
import csv
import json

def csv_to_json(csv_file, json_file):
    """Convert CSV file to JSON"""
    data = []
    
    with open(csv_file, 'r') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            data.append(row)
    
    with open(json_file, 'w') as file:
        json.dump(data, file, indent=4)
    
    print(f"Converted {len(data)} records")

# Usage
csv_to_json('students.csv', 'students.json')
```

### Scenario 4: Configuration Manager

```python
import json

class Config:
    """Manage application configuration"""
    
    def __init__(self, config_file='config.json'):
        self.config_file = config_file
        self.settings = self.load()
    
    def load(self):
        """Load configuration from file"""
        try:
            with open(self.config_file, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            return self.default_config()
    
    def save(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as file:
            json.dump(self.settings, file, indent=4)
    
    def get(self, key, default=None):
        """Get configuration value"""
        return self.settings.get(key, default)
    
    def set(self, key, value):
        """Set configuration value"""
        self.settings[key] = value
        self.save()
    
    def default_config(self):
        """Return default configuration"""
        return {
            'app_name': 'MyApp',
            'version': '1.0',
            'debug': False
        }

# Usage
config = Config()
print(config.get('app_name'))
config.set('debug', True)
```

### Scenario 5: Data Backup

```python
import shutil
import os
from datetime import datetime

def backup_files(source_dir, backup_dir):
    """Create timestamped backup of files"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_path = os.path.join(backup_dir, f'backup_{timestamp}')
    
    try:
        # Create backup directory
        os.makedirs(backup_path, exist_ok=True)
        
        # Copy files
        for filename in os.listdir(source_dir):
            source_file = os.path.join(source_dir, filename)
            if os.path.isfile(source_file):
                shutil.copy2(source_file, backup_path)
        
        print(f"Backup created: {backup_path}")
        return True
    
    except Exception as e:
        print(f"Backup failed: {e}")
        return False

# Usage
backup_files('data', 'backups')
```

---

## Practice Exercises

### Exercise 1: File Statistics

```python
def file_stats(filename):
    """Get statistics about a text file"""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            lines = content.split('\n')
            words = content.split()
            
            return {
                'characters': len(content),
                'words': len(words),
                'lines': len(lines),
                'average_word_length': sum(len(w) for w in words) / len(words)
            }
    except FileNotFoundError:
        return None

stats = file_stats('document.txt')
if stats:
    print(f"Characters: {stats['characters']}")
    print(f"Words: {stats['words']}")
    print(f"Lines: {stats['lines']}")
```

### Exercise 2: Merge CSV Files

```python
import csv

def merge_csv_files(file_list, output_file):
    """Merge multiple CSV files into one"""
    all_data = []
    
    for filename in file_list:
        with open(filename, 'r') as file:
            reader = csv.DictReader(file)
            all_data.extend(list(reader))
    
    if all_data:
        with open(output_file, 'w', newline='') as file:
            fieldnames = all_data[0].keys()
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(all_data)
        
        print(f"Merged {len(all_data)} records into {output_file}")

# Usage
merge_csv_files(['file1.csv', 'file2.csv'], 'merged.csv')
```

### Exercise 3: JSON Data Filter

```python
import json

def filter_json_data(input_file, output_file, condition):
    """Filter JSON data based on condition"""
    with open(input_file, 'r') as file:
        data = json.load(file)
    
    filtered_data = [item for item in data if condition(item)]
    
    with open(output_file, 'w') as file:
        json.dump(filtered_data, file, indent=4)
    
    return len(filtered_data)

# Usage - filter students with age >= 25
count = filter_json_data(
    'students.json',
    'senior_students.json',
    lambda x: x.get('age', 0) >= 25
)
print(f"Filtered {count} records")
```

---

## Key Takeaways 🎯

1. Always use **with** statement for file operations
2. **CSV** for tabular data, **JSON** for structured data
3. Handle **exceptions** when working with files
4. Use **modules** to organize code
5. **Close files** properly to avoid data loss

---

## Next Steps

Master file handling and proceed to **[07-Data-Science-Libraries.md](./07-Data-Science-Libraries.md)** for NumPy and Pandas!

---

**Happy Coding! 🚀**
