# Python Programming - Comprehensive Study Notes
*Generated on: December 4, 2025*

---

## Table of Contents

1. **Python Basics**
2. **Object-Oriented Programming (OOP)**
3. **Advanced Python**
4. **NumPy & Pandas**
5. **Data Visualization**

---

# M1: Python Basics

## Key Topics
- Syntax
- Data Types
- Operators
- Loops
- Functions
- Variables
- Control Flow
- Input
- Output

## Complete Content

Course: MScDS
Python Programming
Module: 1
Preface
In an age dominated by data, technological advances, and the
ever-evolving realm of digitization, the importance of
understanding programming languages, especially Python, has
never been more pronounced. Python stands as one of the most
versatile, user-friendly, and widely utilised languages, serving
both beginners venturing into the programming world and
experts working on cutting-edge research.
This course aims to serve as a comprehensive guide for readers
keen to delve deep into the Python universe. From basic
fundamentals to intricate data structures, from the elegance of
object-oriented programming to the pragmatism of data science,
this work endeavours to encapsulate every nuance of Python.
While it's tempting to view programming as merely typing lines of
code, the truth is more profound. It's about problem-solving,
creativity, and innovation. It's about building solutions and
shaping the future. The topics covered in this course are not just
to impart knowledge of Python's syntax but to kindle the
analytical thought process, nurturing the programmer's ability to
think, design, and implement solutions to complex problems.
Whether you're an aspiring coder, a seasoned developer looking
to add Python to your repertoire, or someone curious about the
world of programming, this book is crafted for you. Journey with
us as we navigate through the captivating maze of Python, one
chapter at a time.
Learning Objectives:
1. Understand the history, philosophy, and core benefits of
Python, and be proficient in setting up a Python
environment.
2. Acquire the skills to effectively utilise Jupyter Notebook for
Python code development, visualisation, and documentation.
3. Identify and differentiate between the fundamental data
types in Python, demonstrating the ability to perform type
conversions and checking.
4. Apply arithmetic, comparison, logical, and other specialised
operators to manipulate and evaluate Python data types and
expressions.
5. Demonstrate proficiency in creating, accessing, and
manipulating the primary data structures in Python including
lists, tuples, sets, and dictionaries.
6. Implement loops for repetitive tasks and define functions for
modular coding, emphasising the importance of control flow
and reusability in programming.
Structure:
1.1 Basics of Python
1.2 Jupyter Notebook
1.3 Data Types in Python
1.4 Operators
1.5 Data Structures
1.6 Loops
1.7 Functions
1.8 Summary
1.9 Keywords
1.10 Self-Assessment Questions
1.11 Case Study
1.12 Reference
1.1 Basics of Python
Python is a high-level, general-purpose programming language,
renowned for its simplicity and readability. Guido van Rossum, a
Dutch programmer, created Python in the late 1980s. Over the
years, Python has been employed in a variety of domains ranging
from web development and data analysis to artificial intelligence
and scientific computations. Its straightforward syntax, inspired
by the English language, makes it easily comprehensible for
beginners.
Syntax: Python prioritises code readability. Its syntax allows
●
developers to express concepts in fewer lines of code than
languages like C++ or Java.
Libraries: Python has a rich set of libraries that can assist in
●
various tasks, eliminating the need to write code from
scratch for many common operations.
Variables: In Python, you don't need to declare variables
●
explicitly. The assignment of a value to a variable
automatically declares it.
History and Philosophy of Python
Guido van Rossum began working on Python in the late 1980s and
released the first version in 1991. He wanted to create a language
that upheld the principle of code readability. This philosophy is
best expressed in "The Zen of Python," a collection of 19
aphorisms that captures the essence and design principles of the
Python language.
Python's name doesn't originate from the snake but is rather
●
a tribute to the British comedy show "Monty Python's Flying
Circus," which Guido was fond of.
The Zen of Python can be accessed by typing import this in
●
the Python interpreter. It emphasises simplicity, clarity, and
the importance of readability.
Features and Benefits of Python
Python has several salient features that make it a choice language
for developers worldwide:
Versatility: Python can be used for web development, data
●
analysis, artificial intelligence, scientific computations, and
more.
Portability: Python is cross-platform, which means Python
●
programs can be run on any operating system without
modification.
Dynamic Typing: Python variables are not bound to a
●
specific data type, making it flexible.
Interpreted Language: Python code is executed line-by-line,
●
which aids in debugging.
Open Source: Python is freely available and supported by a
●
vast community.
Installing Python and Setting Up the Environment
1. Visit the official Python website at python.org.
2. Navigate to the "Downloads" section and choose the version
suitable for your operating system (Windows, macOS, Linux).
3. Follow the installation instructions. Ensure you check the
option "Add Python to PATH" during installation, making it
accessible from the command line.
4. Once installed, you can verify the installation by typing
python --version in the command prompt or terminal.
The Python Interpreter and Interactive Mode
After installation, Python provides two primary modes for
execution:
Script Mode: You write your Python code in a file (with a .py
●
extension) and execute the script using the command
python filename.py.
Interactive Mode (or Shell Mode): This mode is useful for
●
executing Python statements and seeing their results
immediately. Simply type python in the command prompt or
terminal, and you'll be presented with the Python
interactive prompt (>>>). Here, you can type any Python
command and see its output in real-time.
1.2 Jupyter Notebook
Jupyter Notebook is an open-source interactive computational
environment that allows users to create and share documents
containing live code, equations, visualisations, and narrative text.
Originally developed as part of the IPython project, it has grown
into a robust platform widely adopted for data analysis, scientific
research, and education in numerous disciplines, including Python
programming.
Installing and Launching Jupyter Notebook
To use Jupyter Notebook, one must first install it. Given its
relevance with Python programming, it comes conveniently with
the Anaconda distribution, which is a popular distribution for
Python and R.
Steps for Installation:
1. Install Anaconda: Download the appropriate version of
Anaconda for your OS. This will install both Python and
Jupyter Notebook.
2. Installation Check: After installation, you can check the
installation by typing jupyter notebook in your terminal (for
macOS and Linux) or command prompt (for Windows). This
will launch the Jupyter Notebook in your default browser.
Basics of Notebook Interface
Upon launching Jupyter Notebook, you'll be presented with the
dashboard that displays the notebooks and folders in the current
directory.
Key Features of the Interface:
Files Tab: This tab shows the list of files and folders in the
●
current directory.
Running Tab: This tab displays all currently running
●
notebooks.
New Drop-down Button: Used to create a new notebook or
●
a new folder.
Notebook Cells: Once inside a notebook, you can input code
●
or text into cells. There are mainly three types of cells: code
cells, markdown cells, and raw cells. You execute a cell by
pressing Shift + Enter.
Creating and Saving Notebooks
Creating a new notebook is as simple as:
1. Click on the 'New' drop-down button in the dashboard.
2. Select 'Python [default version]'.
3. A new tab will open with an untitled notebook. You can
rename it by clicking on "Untitled" at the top.
To save the notebook:
1. Click on the disk icon or navigate to File > Save and
Checkpoint.
Benefits of Using Jupyter for Python Programming
Using Jupyter Notebook for Python programming offers myriad
benefits:
Interactivity: One can run individual cells and see outputs
●
immediately. This interactive nature is especially useful for
data analysis tasks.
Documentation: The ability to combine narrative text with
●
code makes Jupyter excellent for documentation. This
ensures that the code is not just executable but also
understandable.
Visualisation: Integrates seamlessly with various data
●
visualisation libraries like Matplotlib and Seaborn, allowing
for inline display of plots.
Extensibility: Jupyter supports various programming
●
languages beyond Python, such as R and Julia.
Sharing: Notebooks can be easily shared among peers,
●
facilitating collaborative work. They can also be exported in
various formats like PDF, HTML, etc.
Educational Tool: Given its comprehensive nature, it's a
●
great tool for teaching and learning Python programming,
ensuring students not just write the code but understand it
in a broader context.
1.3 Data Types in Python
In Python, data types are fundamental. They determine the
nature of the data that a variable can store.
1. Common Data Types
Integers
●
Description: Represent whole numbers, both positive
●
and negative.
Example: -3, 0, 42
●
Floats
●
Description: Denote real numbers and are used to
●
represent decimal points.
Example: -2.9, 0.0, 3.14
●
Strings
●
Description: Series of characters. In Python, strings can
●
be enclosed in single ('), double ("), or even triple (''' or
""") quotes.
Example: 'Hello', "Python", '''BCA Course'''
●
Booleans
●
Description: Express a truth value, which can be either
●
True or False.
Usage: Essential in control structures and conditions.
●
Example: True, False
●
2. Type Conversion and Type Checking
Type Conversion
●
Often in programming, there's a need to convert one
●
data type into another.
Python provides built-in functions for these
●
conversions.
int(): Converts a value to an integer.
●
Example: int(3.4) results in 3.
float(): Converts a value to a float.
●
Example: float(5) results in 5.0.
str(): Converts a value to a string.
●
Example: str(10) results in '10'.
bool(): Converts a value to a boolean. Most
●
values translate to True, while some (like 0 and
empty structures) translate to False. Example:
bool(0) results in False.
Type Checking
●
Python offers the type() function to ascertain the data
●
type of a value.
Example: type(3.14) returns <class 'float'>.
●
3. The None Data Type
Description: None is a special data type in Python. It is used
●
to represent the absence of a value or a default parameter.
It is the equivalent of "null" in some other languages.
●
A function that does not explicitly return a value, by
●
default returns None.
Usage:
●
Often used to initialise variables.
●
To check for None, one should use the is keyword.
●
Example: if variable is None:
1.4 Operators
Operators are fundamental building blocks in programming
languages like Python. They allow developers to perform
operations on variables and values, manipulate data, and make
decisions based on conditions. Let's delve into the various types of
operators in Python :
1. Arithmetic Operators:
These operators are used to perform arithmetic
●
calculations.
+: Addition — Adds values on either side of the
●
operator. E.g., a + b.
-: Subtraction — Subtracts right-hand operand
●
from left-hand operand. E.g., a - b.
*: Multiplication — Multiplies values on either
●
side. E.g., a * b.
/: Division — Divides left-hand operand by right-
●
hand operand. E.g., a / b.
//: Floor Division — Divides and returns the
●
largest whole number. E.g., 7 // 2 results in 3.
%: Modulus — Returns the remainder of the
●
division. E.g., 7 % 2 results in 1.
**: Exponentiation — Raises the left-hand
●
operand to the power of the right-hand operand.
E.g., a ** b.
2. Comparison Operators:
Used for comparing two values.
●
==: Equal to — Checks if two operands are equal.
●
If so, returns True.
!=: Not equal to — Checks if two operands are
●
unequal. If so, returns True.
<: Less than — Checks if left-hand operand is less
●
than right-hand operand.
>: Greater than — Similar to the above, but
●
checks for greater than.
<=: Less than or equal to.
●
>=: Greater than or equal to.
●
3. Logical Operators:
Used to combine conditional statements.
●
and: Logical AND — Returns True if both
●
statements are true.
or: Logical OR — Returns True if at least one
●
statement is true.
not: Logical NOT — Returns True if the statement
●
is false.
4. Assignment Operators:
Used to assign values to variables.
●
=: Assigns value from right operand to left
●
operand. E.g., a = b.
+=: Adds right operand to left operand and
●
assigns the result to left operand. E.g., a += b is
equivalent to a = a + b.
-=: Subtracts right from left and assigns. Similar to
●
above.
Similarly, other compound assignment operators
●
like *=, /=, //=, etc., work in a similar manner.
5. Bitwise Operators:
Used for performing operations on bits.
●
&: Bitwise AND.
●
|: Bitwise OR.
●
^: Bitwise XOR (Exclusive OR).
●
~: Bitwise NOT.
●
<<: Left Shift — Shifts left operands' value by the
●
number of bits specified by the right operand.
>>: Right Shift — Operates similarly but shifts to the
●
right.
6. Membership and Identity Operators:
They test for membership in a sequence (like strings,
●
lists, or tuples) and the identity of an object.
in: Checks if a value is present in a sequence.
●
not in: Checks if a value is not present in a
●
sequence.
is: Checks if two variables point to the same
●
memory location.
is not: Checks if two variables don't point to the
●
same memory location.
1.5 Data Structures
In Python, data structures allow us to organise and store multiple
pieces of data in a cohesive and structured manner. Let's delve
into the specifics:
a. Lists
A list is a collection which is ordered and mutable (can be
●
changed).
Lists are written with square brackets, [].
●
fruits = ["apple", "banana", "cherry"]
Key properties:
●
Ordered: The items have a defined order and that
●
order will not change.
Mutable: We can change, add, and remove items after
●
the list has been created.
Allows duplicates: Lists can have items with the same
●
value.
b. Tuples
A tuple is similar to a list in that it can contain multiple items.
●
However, unlike lists, tuples are immutable.
Tuples are written with round brackets, ().
●
colours = ("red", "green", "blue")
Key properties:
●
Ordered: Just like lists, the order of items is preserved.
●
Immutable: Once a tuple is created, you cannot
●
change its contents.
Allows duplicates.
●
c. Sets
A set is an unordered collection of items where every item is
●
unique (no duplicates).
Sets are written with curly brackets, {}.
●
unique_numbers = {1, 2, 3, 4, 4, 5}
Key properties:
●
Unordered: Sets do not record element position.
●
No duplicates: Sets cannot have two items with the
●
same value.
Mutable: You can add and remove items from the set.
●
d. Dictionary
A dictionary is an unordered collection of data in a key:value
●
pair form.
Here's how you might define a dictionary:
●
student = { "name": "Rohan", "age": 20, "course": "BCA" }
Key properties:
●
Unordered: The items do not have a defined order.
●
Mutable: You can change, add, and remove items after
●
the dictionary has been created.
No duplicate keys: Keys must be unique, though values
●
can repeat.
1.6 Loops
Control flow is fundamental to programming. It determines the
order in which code is executed, allowing for more sophisticated
behaviours than just executing one instruction after another in
sequence. One of the core components of control flow in
programming is the concept of loops. Loops allow instructions to
be repeated multiple times, either for a fixed number of iterations
or until a certain condition is met.
The for Loop: Iterating over Sequences
The for loop in Python is used to iterate over sequences (like lists,
tuples, strings, or ranges). With this loop, one can execute a set of
statements for each item in a sequence.
Basic Syntax:
●
for variable in sequence: # code to execute for each item
Examples:
●
Iterating over a list:
●
fruits = ["apple", "banana", "cherry"] for fruit in fruits: print(fruit)
Iterating over a string:
●
for char in "apple": print(char)
The while Loop: Conditional Looping
Unlike the for loop which operates over a sequence, the while
loop keeps executing its body as long as its condition remains true.
Basic Syntax:
●
while condition: # code to execute while condition is true
Example:
●
count = 0 while count < 5: print(count) count += 1
Remember, it's crucial to ensure that the condition becomes false
at some point; otherwise, the loop might run indefinitely, causing
the program to hang or crash.
Loop Control Statements: break, continue, else
These statements provide added control over the flow of loops:
break: Used to exit the loop prematurely.
●
Example:
●
for num in range(10): if num == 5: break print(num)
continue: Skips the rest of the loop's current iteration and
●
jumps to the next iteration.
Example:
●
for num in range(5): if num == 2: continue print(num)
else: This block of code is executed once the loop is finished
●
(i.e., after for has finished iterating or when the while
condition becomes false). Note: The else block won’t be
executed if the loop is terminated by a break statement.
Example:
●
for num in range(5): print(num) else: print("Loop finished!")
1.7 Functions
Functions in programming are similar to functions in mathematics.
They are a sequence of statements that take certain inputs,
process them, and produce outputs. Functions offer several
advantages:
Modularity: They allow you to break down a complex
●
program into smaller, manageable pieces.
Reusability: Once written, a function can be called multiple
●
times from different parts of the program, thereby avoiding
redundancy.
Maintainability: If a bug arises or an update is needed, you
●
only need to modify the function in one place rather than
multiple locations in your code.
Defining and Calling Functions:
In Python, functions are defined using the def keyword followed
by the function name and parentheses.
def greet(): print("Hello, World!")
To call a function, you use its name followed by parentheses:
greet() # This will output "Hello, World!"
Arguments and Parameters: Positional, Default, Keyword:
Functions can take inputs known as parameters. When we call the
function and provide values, they're termed as arguments.
Positional Arguments: These are the arguments passed to a
●
function in the proper position order. The number of
positional arguments needs to match the number of
parameters.
def add(x, y): return x + y add(3, 4) # Here, 3 is the argument for x
and 4 is for y.
Default Arguments: These allow you to assign a default value
●
to parameters.
def greet(name="User"): print(f"Hello, {name}!") greet() # This will
output "Hello, User!" greet("Ali") # This will output "Hello, Ali!"
Keyword Arguments: These allow you to specify arguments
●
by the parameter name.
add(y=5, x=3) # This will also return 8
Return Values and the return Statement:
Functions can return values using the return statement. When a
function encounters the return statement, it exits the function
and returns the specified value.
def square(n): return n * n result = square(5) # result will hold the
value 25
If no return statement is present, or there's no value with return,
the function will return None.
Scope and Lifetime of Variables:
In Python, variables have two primary scopes:
Local Scope: Variables defined inside a function have a local
●
scope and can't be accessed outside that function.
Global Scope: Variables defined outside any function have a
●
global scope and can be accessed from within any function,
provided they're not overshadowed by a local variable.
The lifetime of a variable refers to the period for which the
variable exists in memory. Local variables are destroyed once the
function execution is completed, whereas global variables remain
in memory for the duration of the program.
Anonymous Functions: Lambda Expressions:
Python allows the creation of small anonymous functions using
the lambda keyword. They can have multiple inputs but only one
expression.
double = lambda x: x * 2 print(double(5)) # This will output 10
They're useful when you need a short-lived, simple function and
don't want to formally define it using def.
Built-in Functions in Python:
Python provides a set of built-in functions that are always
available. Some of these are:
print(): Outputs the specified message or value.
●
len(): Returns the length of an object.
●
type(): Returns the type of an object.
●
int(), float(), str(): Convert values to int, float, or string types
●
respectively.
list(), tuple(): Convert values to list or tuple.
●
These are just a few examples; Python has a rich set of built-in
functions that cater to various programming needs.
1.8 Summary
❖Python is a high-level, interpreted programming language
known for its simplicity and readability, emphasising clear,
human-readable code.
❖An open-source interactive web application that allows for
the creation and sharing of documents containing live code,
equations, visualisations, and narrative text.
❖Classification of data items based on the kind of value they
hold, like integers, floats, strings, and booleans, which
dictate the operations possible on them and their storage
method.
❖Symbols that perform arithmetic, comparison, logical,
assignment, bitwise, membership, or identity operations on
values and variables in Python.
❖In-built organisational systems in Python, such as lists
(ordered collections), tuples (immutable sequences), sets
(unordered collections of unique items), and dictionaries
(key-value pairs), designed to store, retrieve, and manage
data efficiently.
❖Structures in Python that allow code to be executed
repeatedly based on a condition or an iterable, with
common types being the for and while loops.
❖Reusable blocks of code in Python that perform a specific
task, can accept input parameters, and return an output.
1.9Keywords
def: The def keyword is used to declare or define a function
●
in Python. It signals the beginning of a function definition,
followed by the function name and parentheses containing
any parameters.
lambda: The lambda keyword allows the creation of
●
anonymous functions (i.e., functions that are not bound to a
name). These functions can have any number of arguments
but only one expression.
in: The in keyword is primarily used to check if a value exists
●
within a sequence (like a list, tuple, or string). It's also used
in for loops to iterate over a sequence.
break: The break keyword is used to exit or "break out of"
●
the loop in which it is placed. Once a break statement is
encountered, the loop terminates and the program
continues with the next line of code outside the loop.
return: The return keyword is used in functions to send a
●
result back to the caller. A function that doesn't have a
return statement implicitly returns None.
dict: The dict keyword is actually a built-in function that
●
creates dictionaries. Dictionaries in Python are collections of
key-value pairs where each key must be unique.
1.10 Self-Assessment Questions
1. How can you differentiate between a list and a tuple in
Python?
2. What is the primary advantage of using Jupyter Notebook
for Python programming over traditional IDEs?
3. Which of the following operators is used for exponentiation
in Python: ^, **, or %?
4. What is the purpose of the break statement in loops?
5. How can you access the values of a dictionary using its keys?
1.11 Case Study
Title: Automation at 'Metro Retail' using Python
Introduction:
Metro Retail', a medium-sized retail chain, struggled with
managing its vast inventory across multiple stores in the city.
Their inventory system was outdated, and the tracking was largely
manual, which often resulted in errors, overstocking, or stockouts.
The management recognized the urgent need for an efficient
system but had budget constraints for an off-the-shelf solution.
Background:
Enter Maya, a final year BCA student with a flair for Python
programming. As part of her internship at 'Metro Retail', she
proposed developing a custom inventory management system
using Python. Python, being an open-source language, would keep
costs down, and its vast libraries would speed up the
development process.
Maya used the pandas library to handle, analyse, and visualise the
inventory data. She integrated the new system with barcode
scanners using the pyzbar library, allowing real-time tracking of
products. For the GUI, she employed tkinter, making the system
user-friendly even for non-tech staff. One of the features Maya
developed was an automatic alert system that notified store
managers when stock levels of a product went below a set
threshold, using the smtplib library to send email alerts.
Once implemented, the inventory discrepancies dropped by 80%.
'Metro Retail' could now make data-driven decisions regarding
restocking, clearance sales, and procurement. Maya's Python-
based solution not only addressed the immediate pain points but
also equipped the retail chain for future scalability.
Questions:
1. What were the primary challenges faced by 'Metro Retail'
regarding its inventory management?
2. How did the use of Python and its libraries assist in creating
a cost-effective solution for 'Metro Retail'?
3. In what significant ways did the new system improve 'Metro
Retail's' operations post-implementation?
1.12 References
1. "Python Crash Course" by Eric Matthes
2. "Automate the Boring Stuff with Python" by Al Sweigart
3. "Fluent Python" by Luciano Ramalho
4. "Learning Python" by Mark Lutz
5. "Effective Python: 90 Specific Ways to Write Better Python"
by Brett Slatkin


---

# M2: Object-Oriented Programming (OOP)

## Key Topics
- Classes
- Objects
- Inheritance
- Polymorphism
- Encapsulation
- Exceptions
- File Handling
- Methods
- Attributes

## Complete Content

Course: MScDS
Python Programming
Module: 2
Learning Objectives:
1. Understanding OOP Paradigm
2. Mastering Classes and Objects
3. Efficient Data Management
4. Deepening Knowledge on Inheritance and Polymorphism
5. Safe Code Execution
6. Enhancing Skills with Advanced Python Tools
Structure:
2.1 Introduction to Object-Oriented Programming (OOP)
2.2 Advantages of OOP
2.3 Classes and Objects
2.4 Variables in OOP
2.5 Constructors and Destructors
2.6 Methods in OOP
2.7 Inheritance: The Pillar of Reusability
2.8 Abstract Class in Python
2.9 Methods Overriding: Polymorphism in Action
2.10 Exception Handling: Ensuring Safe Execution
2.11 Dive into Regular Expressions
2.12 Lambda Functions: Quick and Anonymous
2.13 File Handling in Python: Reading and Writing Data
2.14 Summary
2.15 Keywords
2.16 Self-Assessment Questions
2.17 Case Study
2.18 Reference
2.1 Introduction to Object-Oriented Programming (OOP)
2.1.1 What is Object-Oriented Programming?
Object-Oriented Programming (OOP) is a programming paradigm
that uses "objects" to design and organise code. These objects
represent real-world entities and are a combination of data
(attributes) and the operations (methods) that can act on the data.
OOP is grounded in four primary principles:
Encapsulation: It refers to the bundling of data and methods
●
that operate on that data into a single unit called an object.
This helps in hiding the internal state and requiring all
interaction to be performed through well-defined interfaces.
Inheritance: This principle allows a class to inherit properties
●
and behaviour (methods) from another class. It promotes
code reusability and establishes a parent-child relationship
between classes.
Polymorphism: It enables one interface to be used for a
●
general class of actions. Polymorphism allows objects of
different classes to be treated as objects of a common
superclass. This brings in flexibility and dynamic behaviour
to the code.
Abstraction: Abstraction involves hiding complex
●
implementation details and showing only essential features
of an object. This simplifies complex systems and reduces
the information overload by presenting only relevant details.
OOP is advantageous as it helps in organising and structuring code,
making it more understandable, reusable, and easier to maintain.
It allows developers to model real-world scenarios more
effectively and provides a clear modular structure for programs.
2.1.2 Procedural vs. OOP: A Comparative Overview
To understand the significance of OOP, it's essential to compare it
with the procedural programming paradigm:
Nature of Design:
●
Procedural: Code is written as a sequence of
●
instructions or procedures that operate on data. These
procedures or functions are organised and called as
per the need to perform the desired task.
OOP: Code is designed around objects that represent
●
real-world entities. The behaviour and data related to
a specific entity are bundled together in that object.
Modularity and Code Organization:
●
Procedural: Code is typically organised in a linear
●
manner, often leading to a top-down design structure.
OOP: Code is organised around objects and classes,
●
resulting in a more modular and interconnected
structure. This promotes reusability of code.
Data Handling:
●
Procedural: Data is usually separated from the
●
functions and can be freely accessed and modified.
OOP: Data (attributes) and functions (methods) are
●
encapsulated together in objects. Direct access to an
object's data is restricted, ensuring data integrity.
Scalability and Maintenance:
●
Procedural: As programs grow, they can become more
●
complex and harder to maintain because of the lack of
clear structure and the possibility of code redundancy.
OOP: Due to encapsulation, inheritance, and
●
polymorphism, OOP-based programs are more scalable
and easier to maintain. The modular nature ensures
that changes made to one part of the program have
minimal effects on other parts.
2.2 Advantages of OOP
Object-Oriented Programming (OOP) is a paradigm that models
real-world entities as "objects" which contain both data
(attributes) and procedures (methods) that operate on the data.
Python, while versatile and capable of both procedural and
functional styles, excels particularly in the OOP realm. Here are
the advantages of OOP when coding in Python:
2.2.1. Improved Software Development Productivity
Code Organization: At the heart of OOP lies the concept of
●
dividing a software application into bite-sized chunks, or
objects. These chunks represent entities and can be
developed, tested, and debugged independently. This
compartmentalization fosters a clear understanding and
leads to better productivity.
Conducive to Collaborative Efforts: OOP allows multiple
●
developers to work concurrently on different objects. By
compartmentalising code, developers can work in parallel
without constantly stepping on each other's toes.
Intuitive Mapping: Since OOP imitates real-world systems
●
and entities, it offers an intuitive way to design software.
This makes the software design process more natural and
productive.
2.2.2. Enhancing Software Modularity
Cohesion: Objects encapsulate related data and functions,
●
making sure that everything related is housed under a single
entity. This high cohesion often leads to better
maintainability.
Decoupling: By design, OOP promotes the decoupling of
●
modules. The independence between objects ensures that a
change in one object does not ripple and cause unintended
consequences in other parts of the application.
2.2.3. Encapsulation: Tightening the Information Knot
Data Protection: Encapsulation is the bundling of data and
●
methods that act on that data within a single unit (object).
This ensures that the internal workings of an object are
shielded from outside interference and misuse.
Controlled Access: Python supports private and protected
●
access specifiers which can prevent unintended data access
and modification. Although Python's approach to privacy is
more of a convention (using underscores), it still promotes
good encapsulation practices.
2.2.4. Reusability: Why Reinvent the Wheel?
Inheritance: Python's OOP allows classes to inherit
●
attributes and behaviours from other classes. This means
that common functionalities don't need to be rewritten,
leading to faster development and reduced errors.
Code Recycling: Once an object is created, it can be reused
●
across multiple projects. This not only speeds up software
development but also ensures consistency across projects.
2.2.5. Flexibility Through Polymorphism
Single Interface, Multiple Methods: Polymorphism allows
●
objects of different classes to be treated as objects of a
common super class. In Python, polymorphism is achieved
with ease, making it simpler for functions to operate on data
of different types without knowing their exact class.
Dynamic Typing: Python's dynamic typing complements
●
polymorphism. It inherently supports polymorphism by
allowing a single function or method to work with
arguments of any type, as long as they support the expected
operation.
2.3 Classes and Objects
Classes and objects are foundational concepts in object-oriented
programming (OOP). At its core, OOP promotes the idea of
creating reusable pieces of code that mimic real-world entities or
concepts. These entities, described using classes, can be
manipulated through objects. To further clarify these concepts,
we'll break them down step-by-step.
2.3.1. Defining a Class
Definition: A class is a blueprint or prototype for creating
●
objects (specific instances of the class). It is a user-defined
data type that holds its own data members (often called
attributes) and member functions (commonly known as
methods).
Basic Syntax:
●
ClassName: # Attributes and methods go here pass
Example: Consider a class Student which might have
●
attributes like name and age, and methods such as
display_details().
class Student: def __init__(self, name, age): self.name = name
self.age = age def display_details(self): print(f"Name: {self.name},
Age: {self.age}")
2.3.2. Creating an Object: Instances in Action
Definition: An object is an instance of a class. It is a concrete
●
realisation of the class and can be thought of as a variable of
the class type. Each object will have its own set of attributes
as defined by the class.
Instantiating Objects: Using the previously defined Student
●
class, here's how you create an object:
student1 = Student("Aarav", 20)
Here, student1 is an object (or instance) of the Student class.
Accessing Attributes and Methods: Using the object, you
●
can access the attributes and methods defined within the
class.
print(student1.name) # Output: Aarav student1.display_details() #
Output: Name: Aarav, Age: 20
2.3.3. Attributes and Behaviours: Understanding Properties and
Methods
Attributes (Properties):
●
These are the variables that belong to a class. They
●
provide characteristics to the class.
In our Student class example, name and age are
●
attributes.
Methods:
●
These are functions that belong to a class and define
●
behaviours/actions.
The method display_details() in our Student class
●
example is a behaviour of the student, showcasing how
the details can be displayed.
Distinguishing Attributes and Methods:
●
While attributes represent the state of an object (like
●
the name and age of a student), methods operate on
that state and may produce or change it.
2.4 Variables in OOP
Object-oriented programming (OOP) is a paradigm that employs
"objects" to design applications and software. These objects are
instances of classes which are blueprints that define the
behaviour and characteristics, the latter often being represented
by variables. In Python, and specifically in OOP, understanding the
types and scopes of variables is crucial. Let’s delve deeper into
this.
2.4.1. Instance Variables: Unique for Each Object
Instance variables, also known as object variables, are variables
that are associated with an object. Each instance or object of a
class has its own copy of these variables, ensuring their
uniqueness per object.
Characteristics:
●
Uniqueness: Each object retains its own unique copy
●
of instance variables. Changing the variable for one
object doesn't impact others.
Lifespan: The lifespan of instance variables is tied to
●
the lifespan of the object. Once the object is destroyed,
its instance variables are also cleared from memory.
Usage in Python:
●
class Student: def __init__(self, name, age): self.name = name #
instance variable self.age = age # instance variable student1 =
Student('Rahul', 20) student2 = Student('Priya', 22)
Here, name and age are instance variables. Although both
student1 and student2 are of the class Student, they have
different values for these variables.
2.4.2. Class Variables: Shared Across Objects
Class variables, sometimes known as static variables, are variables
that are shared across all instances or objects of a class. They are
not tied to any single object but to the class itself.
Characteristics:
●
Shared Value: If one object modifies a class variable,
●
the change is reflected in all other objects of the same
class.
Lifespan: Class variables remain in memory as long as
●
the class exists in the runtime, and they are shared
among all objects of that class.
Usage in Python:
●
class Student: university_name = "BCA University" # class variable
def __init__(self, name, age): self.name = name self.age = age
student1 = Student('Rahul', 20) student2 = Student('Priya', 22)
Here, university_name is a class variable. Both student1 and
student2 will share the same value for this variable. If it's changed
using Student.university_name, the change will reflect across
both student objects.
2.4.3. Understanding Variable Scope and Lifetime
Scope:
●
Scope refers to the part of the code where a variable
●
can be accessed or modified. In OOP, instance
variables are accessible within the methods of a class
and have object-level scope. On the other hand, class
variables have class-level scope and can be accessed
both inside and outside the class methods, using the
class name.
Lifetime:
●
The lifetime of a variable refers to the duration for
●
which it remains in memory. For instance variables,
their lifetime is as long as the object they are
associated with. Once the object is garbage collected,
the variables are also destroyed. Class variables, on the
other hand, remain as long as the program execution
continues and the class remains in memory.
2.5 Constructors and Destructors
Python, as an object-oriented programming language, uses special
methods to initialise and finalise the instances of its classes. Two
of these special methods are the constructor (__init__) and the
destructor (__del__). We will delve deeper into the understanding
of these methods, their applications, and the lifecycle of an object
in Python.
2.5.1. Introduction to Constructors: The __init__ Method
A constructor is a special method that gets called when an
instance of the class is created. In Python, this method is named
__init__.
Key Points:
The __init__ method is automatically invoked whenever a
●
new object is created from a class.
It can accept parameters, which can be used to initialise the
●
attributes of the object.
A typical use of the constructor is to set the initial state of the
object.
Example:
class Student: def __init__(self, name, roll_no): self.name = name
self.roll_no = roll_no student1 = Student("Ravi", "BCA001")
In this example, whenever a Student object is created, its name
and roll_no attributes are initialised with the values provided.
2.5.2. Utilising Destructors: The __del__ Method
A destructor is a special method that gets called when an instance
is about to be destroyed. Python's garbage collector runs during
the program execution and clears objects that are no longer used.
Before it does this, it calls the __del__ method of that object.
Key Points:
It's less commonly used than the __init__ method because
●
Python has an efficient garbage collector.
Manual memory management is not usually required, but
●
the __del__ method provides a place where resources can
be released or cleanup code can be written if necessary.
Example:
class Student: def __init__(self, name, roll_no): self.name = name
self.roll_no = roll_no def __del__(self): print(f"{self.name} with
roll no {self.roll_no} is being deleted") student1 = Student("Ravi",
"BCA001") del student1 # This will print: "Ravi with roll no BCA001
is being deleted"
Here, when the student1 object is deleted, a message is displayed,
thanks to the __del__ method.
2.5.3. Life Cycle of an Object
Understanding the life cycle of an object is crucial in grasping how
and when constructors and destructors are called. Here's a
breakdown:
1. Creation of the Object: When an object is created using the
class, the __init__ method is automatically called to initialise
its attributes.
2. Usage of the Object: After creation, the object is in use,
meaning that there are references pointing to it. During this
phase, its methods can be invoked, and its attributes can be
accessed or modified.
3. Deletion of References: Over time, some references to the
object may be deleted or go out of scope. However, as long
as at least one reference to the object exists, it remains in
memory.
4. Object Deletion: When the last reference to the object is
removed, it becomes eligible for garbage collection. Before
the object is destroyed, the __del__ method is called.
5. Memory Cleanup: Eventually, the garbage collector will
reclaim the memory occupied by objects that have no
references pointing to them.
2.6 Methods in OOP
Object-oriented programming (OOP) is a paradigm that allows
programmers to model real-world objects and their interactions
using classes and objects. A vital component of this approach is
methods, which are functions defined inside a class and allow
objects of that class to perform specific actions. Methods provide
behaviour to the objects. In Python, there are three main types of
methods: instance methods, class methods, and static methods.
2.6.1. Understanding Instance Methods
Instance methods are perhaps the most commonly used among
the three types. They work on the principle of handling data
pertaining to an instance (or object) of the class.
Definition: Instance methods take self as their first
●
parameter, which refers to the object being acted upon.
Example:
class Student: def __init__(self, name, age): self.name = name
self.age = age def display(self): return f"{self.name} is {self.age}
years old."
Accessing: They are accessed using an object of the class.
●
student1 = Student("Arun", 20) print(student1.display())
Usage: These methods can modify the object's state and can
●
also access and modify class-level attributes if necessary.
2.6.2. Class Methods vs. Static Methods
While instance methods deal with individual objects, class
methods and static methods deal with the class itself.
Class Methods:
●
Definition: These methods take a reference to the
●
class, cls, as their first parameter. They are defined
using the @classmethod decorator.
Example:
class MyClass: class_var = 10 @classmethod def
modify_class_var(cls, new_value): cls.class_var = new_value
Accessing: They are accessed using the class itself,
●
though they can also be accessed using an instance.
MyClass.modify_class_var(15)
Usage: Class methods can't modify instance-specific
●
data but can modify class-level attributes.
Static Methods:
●
Definition: These methods don't take any special first
●
parameter like self or cls. They behave like regular
functions but belong to a class's namespace. They are
defined using the @staticmethod decorator.
Example:
class MyClass: @staticmethod def utility_function(x, y): return x +
y
Accessing: Like class methods, static methods can also
●
be accessed using both the class and its instances.
result = MyClass.utility_function(10, 20)
Usage: Static methods can't modify either instance or
●
class-specific data. They're often used for utility
functions that don’t need to access or modify any data
from the instance or class.
2.6.3. When to Use Which Method?
Choosing between instance methods, class methods, and static
methods is a design decision that depends on the specific
functionality you aim to implement.
Instance Methods: Opt for these when you need to deal
●
with instance-specific data or when you want to modify the
object's state.
Class Methods: If you wish to change class-level attributes
●
or need to work with the class itself rather than instances,
class methods are the way to go. They are also often used as
factory methods to create class instances in alternative ways.
Static Methods: When the method's functionality doesn't
●
depend on instance or class-specific data and doesn't need
to modify either, static methods are suitable. They provide a
way to logically group utility functions within the class.
2.7 Inheritance: The Pillar of Reusability
Inheritance, as the cornerstone of object-oriented programming,
facilitates reusability and establishment of hierarchical
relationships between classes. For a programmer, understanding
inheritance is tantamount to harnessing the true potential of code
reusability, simplification, and organisation.
2.7.1. Basics of Inheritance
Inheritance allows a new class to absorb the properties and
behaviours of an existing class, paving the way for the creation of
hierarchical structures. The existing class is commonly referred to
as the 'base' or 'parent' class, while the new class deriving
properties is termed as the 'derived' or 'child' class.
Parent Class: This is the class whose properties and methods
●
are inherited. It is sometimes also referred to as the
superclass.
Child Class: This is the class that inherits from another class.
●
It can add or override properties and methods of the parent
class. Often called the subclass.
For example, consider a 'Vehicle' class as the parent class. The
derived classes could be 'Car', 'Bike', etc. They would inherit
general properties like 'speed' or 'colour' from 'Vehicle' but could
also have specific properties unique to them.
2.7.2. Single and Multiple Inheritance
Python supports a range of inheritance patterns, primarily
categorised into single and multiple inheritance.
Single Inheritance: When a child class inherits from only one
●
parent class, it's termed as single inheritance. It's a
straightforward mechanism, allowing a linear hierarchy.
For instance, if we have a 'Vehicle' class and a 'Car'
●
class derived from it, this demonstrates single
inheritance.
Multiple Inheritance: Python, unlike many other
●
programming languages, supports multiple inheritance
where a child class can inherit from multiple parent classes.
This introduces flexibility but also complexities.
For instance, if there's a 'Pet' class and a 'Mammal'
●
class, a derived class 'Dog' could potentially inherit
from both, signifying that a dog is both a pet and a
mammal.
However, care must be taken due to the "Diamond
●
Problem" – a complication arising when a class inherits
from two or more classes that have a common base
class.
2.7.3. The Power of the Super() Function
The super() function in Python holds special significance in the
realm of inheritance. It is a built-in function that, in the derived
class, returns a temporary object of the superclass, allowing the
derived class to access its methods.
Usage: Often used to call the constructor of the parent class,
●
enabling the initialization of attributes in the child class.
Avoiding Redundancy: By leveraging super(), one can avoid
●
hard-coding the name of the base class, making code more
maintainable.
Working with Multiple Inheritance: super() can also be used
●
to tackle the challenges posed by multiple inheritance,
ensuring that base class constructors are invoked in a
consistent order.
For instance, in a derived class 'Car' that inherits from 'Vehicle',
one can initialise attributes using:
def __init__(self, make, model): super().__init__(make) self.model
= model
2.8 Abstract Class in Python
2.8.1. Understanding Abstract Classes
An abstract class in Python acts as a foundational blueprint for
other classes. It allows you to define methods that must be
implemented within any child classes built from the abstract class.
Abstract classes cannot be instantiated directly; that is, you can't
create an object from an abstract class. Instead, you derive child
classes from them, ensuring that the derived classes provide
concrete implementations of the abstract methods.
Key Points:
Foundation: Serves as a base for other classes.
●
Not Instantiable: You cannot create an object from an
●
abstract class.
Forces Implementation: Ensures that any derived class
●
provides specific implementations of certain methods.
2.8.2. Abstract Methods: The Art of Defining a Blueprint
Abstract methods are the heart of abstract classes. They are
methods that are declared in the abstract class but don't have any
implementation. When a class is derived from an abstract class, it
must provide an implementation for all the abstract methods
present in the parent class. Otherwise, the derived class becomes
abstract as well.
For example, if you have an abstract class Shape with an abstract
method area(), any derived class like Circle or Rectangle must
provide the logic to compute the area for that specific shape.
In Python, abstract classes and abstract methods can be created
using the ABC (Abstract Base Class) module. For example:
from abc import ABC, abstractmethod class Shape(ABC):
@abstractmethod def area(self): pass
Key Points:
No Implementation: Abstract methods are declared but not
●
implemented in the abstract class.
Mandatory Override: Child classes must provide an
●
implementation for these methods.
Use of ABC Module: Python’s ABC module is used to create
●
abstract classes and methods.
2.8.3. Why Use Abstract Classes?
Abstract classes offer a structured way to derive classes and
ensure consistency and conformity to a defined interface or
contract. They promote reusability and provide a clear and
concise representation of what a derived class should contain.
Here's why they are beneficial:
Consistency: Ensures all derived classes follow the same
●
pattern or blueprint, making it easier to predict and work
with derived class functionalities.
Prevents Direct Instantiation: Since abstract classes can't be
●
instantiated, they ensure that only specific implementations
of the class (i.e., child classes) can be created, which can
prevent potential errors in the program.
Modularity: Promotes modular and clean design, as abstract
●
classes can be extended to create more specialised classes
without altering the original abstract class.
Polymorphism: Enables polymorphism by allowing different
●
derived classes to use methods with the same name but
with different implementations.
In essence, the use of abstract classes in Python aids in
establishing a structure that enhances the robustness, clarity, and
scalability of your software design.
2.9 Methods Overriding: Polymorphism in Action
2.9.1. What is Method Overriding?
Method Overriding is one of the foundational concepts of object-
oriented programming in Python and most other OOP languages.
It pertains to the ability of a subclass to provide a specific
implementation of a method that is already defined in its
superclass. The purpose of overriding is to change or enhance the
behaviour of the inherited method to cater to the specific needs
of the subclass. When a method in the subclass has the same
name, parameters, and return type as a method in the superclass,
and the subclass provides its own version of the method, it is said
to have overridden that method.
For instance, consider a superclass named Vehicle with a method
called description(). If we have a subclass called Car that also
defines the description() method, then the version in the Car
subclass will override the one in the Vehicle superclass when an
object of the Car class invokes it.
2.9.2. Benefits of Method Overriding
There are several advantages associated with method overriding:
Specificity: Subclasses can provide a specific implementation
●
of a method that better fits its distinctive behaviour or
attributes, thus allowing more meaningful behaviour for
objects of the subclass.
Code Reusability: The subclass can reuse the code from its
●
superclass and only override the specific methods where a
different behaviour is required. This reduces redundancy
and keeps the code DRY (Don't Repeat Yourself).
Flexibility: Overriding ensures that a subclass can be both,
●
an extension of its superclass and also unique in its
behaviour where necessary. It offers the flexibility to design
subclasses that fit the nuances of their specific applications.
Polymorphic Behaviour: It forms the foundation of
●
polymorphism in object-oriented programming, enabling
objects of different classes to be treated as objects of a
common superclass. Through overriding, a single function
call can execute different methods for different object types.
2.9.3. Rules for Overriding Methods
While method overriding offers numerous benefits, there are
certain rules and conventions that need to be followed in Python:
Same Method Name: The name of the method in the
●
subclass must be the same as the one in the superclass to
override it.
Same Parameters: The overridden method in the subclass
●
should have the same parameters (or a subset of them) as
the method in the superclass.
Covariant Return Type: In some programming languages,
●
the return type of the overriding method should match
exactly with the overridden method. However, in Python,
due to its dynamic type nature, strict return type matching
isn't enforced.
Access Level: You cannot have a more restrictive access
●
level for the overridden method in the subclass. For instance,
if a method is public in the superclass, it cannot be made
private in the subclass.
Invocation of Superclass Method: Within the subclass, if
●
needed, the method of the superclass can be invoked using
the super() function.
No Overriding of Private Methods: Private methods (those
●
prefixed with double underscores) cannot be overridden as
they aren't accessible outside their class.
2.10 Exception Handling: Ensuring Safe Execution
2.10.1. Introduction to Exceptions
Exceptions are unpredictable events that occur during the
execution of a program. They usually arise due to invalid
operations, unexpected inputs, or system errors. In Python,
exceptions disrupt the normal flow of a program, potentially
causing it to terminate abruptly.
Origin of Exceptions: Exceptions can arise from various
●
sources. Some common origins include:
Invalid data type operations (e.g., dividing a string by
●
an integer).
Accessing non-existent data (e.g., fetching a non-
●
existent key from a dictionary).
System and environment-related issues (e.g., file not
●
found).
Need for Handling Exceptions: In a professional setting,
●
applications should never crash without providing a
meaningful message to the user or logging the error. Proper
handling of exceptions ensures that:
Users receive useful feedback.
●
Critical resources are closed or cleaned up
●
appropriately.
Application remains robust and reliable.
●
2.10.2. Try, Except, Finally: The Safety Trio
Python provides built-in mechanisms to handle exceptions
gracefully using the try, except, and finally statements.
Try Block: The primary set of operations that might throw
●
exceptions are wrapped inside this block.
try: # Code that might throw exception
Except Block: If an exception is raised in the try block, the
●
code within the corresponding except block is executed.
except ExceptionType: # Handle the exception
You can have multiple except blocks for different types
●
of exceptions.
A generic exception can be used to catch all exceptions,
●
but it's often better to be specific.
Finally Block: This block of code will run regardless of
●
whether an exception was raised.
finally: # Code to be executed irrespective of exception
occurrence
Example:
try: result = 10 / 0 except ZeroDivisionError: print("Cannot divide
by zero!") finally: print("This will print no matter what.")
2.10.3. Custom Exception Creation
While Python provides many built-in exceptions, there are
scenarios where we might want to define our own exceptions to
indicate specific error conditions.
Defining Custom Exceptions: Custom exceptions are derived
●
from Python's base Exception class. To define a custom
exception, we simply inherit from the base class or another
derived exception class.
class CustomError(Exception): pass
Raising Custom Exceptions: Once the custom exception is
●
defined, it can be raised using the raise keyword.
if some_condition: raise CustomError("This is a custom exception
message.")
Benefits of Custom Exceptions:
●
Enhance code readability by indicating specific error
●
conditions.
Provide more detailed and domain-specific error
●
messages to users or developers.
Aid in better error tracking and resolution.
●
2.11 Dive into Regular Expressions
2.11.1. What are Regular Expressions?
Regular expressions, often abbreviated as "regex" or "regexp", are
sequences of characters that define a search pattern. These
search patterns can then be used to match, search, and extract
parts of strings. Developed in the 1950s, regular expressions have
become an essential tool in the programmer's toolkit. They are
powerful and versatile, used in various programming languages
including Python.
In Python, regular expressions are implemented through the re
module, allowing for the application of these complex string-
matching operations directly in the language.
2.11.2. Basic Patterns and Matching
To utilise regex in Python, we begin with basic patterns. At the
core, every character matches itself. However, certain characters
have special meanings:
Literals: The simplest form of pattern. E.g., a would match
●
the character 'a'.
Example:
●
import re pattern = re.compile('a') result = pattern.search('apple')
print(result.group()) # Output: a
Special Characters: Characters like . ^ $ * + ? { } [ ] \ | ( ) are
●
special in the regex context.
.: Matches any character (except newline \n).
●
^: Matches the start of a string.
●
$: Matches the end of a string.
●
*: Matches 0 or more repetitions of the preceding
●
character or group.
+: Matches 1 or more repetitions of the preceding
●
character or group.
?: Matches 0 or 1 repetition of the preceding character
●
or group.
Character Classes: Defined by square brackets [] and match
●
any one of the enclosed characters.
Example:
●
[aeiou] matches any vowel.
●
[^aeiou] matches any non-vowel.
●
2.11.3. Advanced Regular Expression Operations
As we delve deeper, regular expressions provide a plethora of
advanced operations to refine our search:
Predefined Character Classes: There are shorthand
●
notations for commonly used character classes.
\d: Matches any digit (equivalent to [0-9]).
●
\D: Matches any non-digit.
●
\w: Matches any word character (equivalent to [a-zA-
●
Z0-9_]).
\W: Matches any non-word character.
●
\s: Matches any whitespace character.
●
\S: Matches any non-whitespace character.
●
Grouping and Capturing: With (), you can group patterns
●
together, facilitating operations like repetition and capturing
for later retrieval.
Example:
●
pattern = re.compile('(ab)+') result = pattern.search('ababab')
print(result.group()) # Output: ababab
Non-Capturing Groups and Positive/Negative Lookahead:
●
Non-Capturing Groups: (?:...): Groups the expression
●
without capturing it.
Positive Lookahead: (?=...): Asserts that what follows
●
matches the enclosed pattern but doesn't consume
characters.
Negative Lookahead: (?!...): Asserts that what follows
●
doesn't match the enclosed pattern.
Flags: Modify the behaviour of the regex operations.
●
re.I or re.IGNORECASE: Makes the match case-
●
insensitive.
re.M or re.MULTILINE: Allows ^ and $ to match the
●
beginning/end of each line.
re.S or re.DOTALL: Allows . to match any character
●
including newline.
2.12 Lambda Functions: Quick and Anonymous
2.12.1. Introduction to Lambda Functions
Lambda functions, commonly referred to as ‘anonymous
functions’, are a unique feature in Python and several other
programming languages. Unlike standard functions that are
defined using the def keyword and have a name, lambda
functions are defined using the lambda keyword and don't have a
name. These are succinct, one-liner functions that can be used
wherever function objects are required. Lambda functions are
particularly useful when we need a short-lived, small function for
a specific task and don't want to formally name it or define it
using multiple lines.
2.12.2. Syntax and Use Cases
Syntax:
lambda arguments: expression
lambda: The keyword to define an anonymous function.
●
arguments: The parameters the function accepts.
●
expression: A single expression will return when called.
●
Remember, this function can only have one expression and
doesn’t allow multiple statements.
Use Cases:
Functional Programming: With functions like map(), filter(), and
reduce(), lambda functions can be employed to provide quick,
throw-away functionalities.
numbers = [1, 2, 3, 4] squared_numbers = list(map(lambda x: x**2,
numbers))
Sorting Lists by Custom Criteria: Lambda functions are beneficial
when we want to sort lists based on some custom criteria.
students = [{'name': 'John', 'grade': 90}, {'name': 'Doe', 'grade': 85}]
students_sorted_by_grade = sorted(students, key=lambda x:
x['grade'], reverse=True)
Short Callbacks: In frameworks or libraries where we need to
provide a short callback function, lambda can be an effective
choice.
2.12.3. Advantages and Limitations
Advantages:
Conciseness: Lambda functions promote concise code. For
●
quick, small functions, lambda offers a neat one-liner
solution.
Inline Declaration: They can be declared in-line, right where
●
you need them, making code more readable and organised.
Functional Programming: They seamlessly integrate with
●
Python’s functional programming tools like map(), filter(),
and reduce().
Limitations:
Simplicity Constraint: Due to their one-expression limitation,
●
lambda functions are not suitable for complex functionalities.
Readability Concerns: Overusing lambda functions or using
●
them in non-traditional scenarios can make code less
readable for those unfamiliar with the concept.
Debugging: Lambda functions don't have a name, which can
●
make debugging slightly challenging, as the traceback
doesn't provide a function name.
2.13 File Handling in Python: Reading and Writing Data
2.13.1. Basics of File I/O:
In Python, File Input/Output (I/O) operations play a pivotal role
when you're working with data. It's essential to be proficient in
reading from and writing to files, as it enables data persistence
beyond the execution of your script. Typically, you will find file
operations being used to save logs, read configurations, store user
data, and more.
Opening Files: Use the built-in open() function. The syntax is
●
open(filename, mode), where filename is the name of the
file you wish to open and mode specifies in which mode the
file should be opened.
Reading from Files: Once a file is opened in read mode ('r'),
●
you can read its contents using methods like read(),
readline(), and readlines().
Writing to Files: To write data to a file, you must open it in
●
write mode ('w'). Use the write() method to insert data. If
the file doesn't exist, Python will create one. Be cautious
though: opening an existing file in write mode will overwrite
its contents.
Closing Files: After performing file operations, always close
●
the file using the close() method to free up system resources.
2.13.2. Different File Modes:
Python offers several modes for file operations, allowing for
flexibility based on the required task:
'r': Read mode. Open the file for reading (default).
●
'w': Write mode. Open the file for writing. Creates a new file
●
if it doesn't exist, or truncates the file if it exists.
'a': Append mode. Open the file for writing. Creates a new
●
file if it doesn't exist. If the file exists, the new data will be
appended to the end.
'b': Binary mode. Reads or writes the file in binary format
●
(e.g., rb or qb).
'x': Exclusive creation mode. Opens the file for exclusive
●
creation. If the file already exists, the operation will fail.
't': Text mode. This is the default mode and can be
●
combined with other modes (e.g., rt or wt).
2.13.3. Handling Exceptions During File Operations:
As with any operation, file I/O might encounter issues, such as
trying to open a non-existent file or writing to a file that's read-
only. Exception handling is crucial to manage these unpredictable
scenarios gracefully:
FileNotFoundError: Raised when the file specified cannot be
●
found. This typically happens when trying to read a file that
doesn’t exist.
PermissionError: Occurs when there's an attempt to open a
●
file in a mode for which you don't have the necessary
permissions, e.g., trying to write to a read-only file.
IOError: A more generic error that is raised for various I/O-
●
related reasons.
Here's an example of handling exceptions during file operations:
try: with open('example.txt', 'r') as file: content = file.read() except
FileNotFoundError: print("The specified file does not exist.")
except PermissionError: print("Permission denied to read the file.")
except IOError: print("An I/O error occurred.")
In the above snippet, using the with statement ensures that the
file is closed after its suite finishes, even if an exception is raised.
2.14 Summary
❖A programming paradigm based on the concept of "objects",
which encapsulate data and functionalities. OOP emphasises
reusability, abstraction, and modularity.
❖A class defines a blueprint or prototype for creating objects
(specific instances). Objects represent real-world entities in
the program and encapsulate data and methods to operate
on the data.
❖Special methods in a class. A constructor (__init__) initialises
an object when it's created, while a destructor (__del__)
cleans up resources when the object is no longer needed.
❖A mechanism allowing a new class to inherit properties and
behaviours (methods) from an existing class, promoting
code reusability and creating a relationship between the
parent (superclass) and child (subclass).
❖A feature of OOP where a subclass provides a specific
implementation of a method already defined in its
superclass, allowing the subclass to exhibit unique behaviour.
❖A process in Python to handle runtime errors gracefully
using try, except, and finally blocks, ensuring the program
doesn't crash unexpectedly and can handle or report errors
in a controlled manner.
2.15 Keywords
Encapsulation: Encapsulation is one of the fundamental
●
concepts in object-oriented programming (OOP). It refers to
the bundling of data (attributes) and methods (functions)
that operate on the data into a single unit or class.
Encapsulation also restricts direct access to some of the
object's components, which is a means of preventing
unintended interference and misuse of the data. In Python,
this can be achieved using private and protected access
modifiers, denoted by underscores (_ and __) before
variable and method names.
Polymorphism: Polymorphism, derived from Greek meaning
●
"many shapes", allows objects of different classes to be
treated as objects of a common superclass. It's the ability for
different classes to be treated as instances of the same class
through inheritance. The most common use of
polymorphism is when a parent class reference is used to
refer to a child class object, especially in method overriding
where a child class can provide a specific implementation of
a method that's already defined in its parent class.
Abstract Class: An abstract class is a class that cannot be
●
instantiated, and it's meant to serve as a base class for other
classes. Abstract classes may contain abstract methods,
which are methods that have no body (i.e., they're not
implemented). Child classes inheriting from abstract classes
are required to provide implementations for these abstract
methods, ensuring a certain level of contract or structure in
the child classes.
Exception Handling: Exception handling in programming
●
refers to the process of responding to exceptional
circumstances (like runtime errors) by transferring control to
special functions or blocks of code. In Python, this is typically
managed using the try, except, and finally blocks. This
process allows developers to handle errors gracefully,
ensuring the program can continue running or terminate
safely without crashing.
Regular Expressions: Regular expressions, often abbreviated
●
as "regex", are sequences of characters that define a search
pattern. In Python, the re module provides functions to work
with regular expressions. They can be used for string
searching, matching, splitting, and more. Regex is a powerful
tool for text processing and parsing tasks.
Lambda Function: In Python, a lambda function is a small,
●
anonymous function defined using the lambda keyword.
Unlike regular functions declared using the def keyword,
lambda functions can have any number of arguments but
only one expression. The expression is evaluated and
returned when the lambda function is called. Lambda
functions are used when a short, simple function is needed
for a short period of time and doesn't require a formal name.
2.16 Self-Assessment Questions
1. How does Object-Oriented Programming (OOP) improve
software development productivity compared to procedural
programming?
2. What is the primary purpose of the __init__ method in a
Python class?
3. Which type of method, among instance methods, class
methods, and static methods, is most appropriate for
operations that do not require access to instance-specific or
class-specific data?
4. What is the difference between method overriding and
method overloading in Object-Oriented Programming?
5. Which file mode in Python would you use if you need to
read from the beginning of a file and then append data at
the end?
2.17 Case Study
Title: Streamlining Warehouse Inventory Management Using
Python
Introduction
A medium-sized manufacturing company named 'GearTech' in
Pune, India, specialises in producing automotive parts. Their
warehouse handles hundreds of distinct parts, each with different
storage requirements and turnover rates. Managing the inventory
manually had become a cumbersome process and was prone to
errors. They often faced issues like stock shortages or over-
ordering, leading to increased costs.
Background:
GearTech's inventory management was primarily spreadsheet-
based. Every week, a team of three employees would manually
tally the physical stock, update the spreadsheets, and then
determine what needed to be ordered or moved. This not only
consumed significant man-hours but also led to inaccuracies due
to human errors, miscounts, and outdated spreadsheet templates.
Solution:
To modernise their inventory management system, GearTech
turned to Python. A BCA intern from a local college developed a
Python-based application that utilised a barcode scanner. Each
item, when received or dispatched, was scanned, automatically
updating the inventory in real-time. The application also
incorporated features such as:
Alert System: Notifying when stock levels of a particular item
●
went below a predefined threshold.
Predictive Analysis: Using historical data to predict future
●
stock requirements and adjust orders accordingly.
Automated Reporting: Generating weekly, monthly, and
●
annual inventory reports with a single click.
The system was developed using Python's Flask framework for the
web interface, SQLite for database management, and PyBarcode
for integrating barcode functionalities.
Outcome:
Within a few months of implementing the Python-based system,
GearTech noticed a 50% reduction in man-hours spent on
inventory management. There were fewer stock shortages, and
the over-ordering issue was almost eliminated. The system also
allowed for better warehouse space utilisation due to efficient
stock prediction
Questions:
1. How did the Python-based system improve the efficiency of
GearTech's inventory management?
2. What Python tools and libraries were instrumental in
developing the new inventory management system?
3. How can the system be further enhanced using other Python
libraries or functionalities to anticipate future challenges?
2.18 References
1. "Python Crash Course" by Eric Matthes
2. "Fluent Python: Clear, Concise, and Effective Programming"
by Luciano Ramalho
3. "Python Programming: An Introduction to Computer
Science" by John Zelle
4. "Object-Oriented Programming in Python" by Michael
Goldwasser and David Letscher
5. "Effective Python: 90 Specific Ways to Write Better Python"
by Brett Slatkin


---

# M3: Advanced Python

## Key Topics
- Strings
- Data Structures
- Time Complexity
- Searching
- Sorting
- Recursion
- List Comprehension
- Lambda
- Map
- Filter

## Complete Content

Course: BCA/MSc DS
Python Programming
Module: 3
Learning Objectives:
1. Grasp Basic Coding Concepts
2. Master String Manipulation
3. Deepen Knowledge in Data Structures
4. Analyse Time Complexity
5. Implement Searching and Sorting Techniques
6. Apply Advanced Techniques
Structure:
3.1 Dive into Strings
3.2 Delving Deeper into Data Structures
3.3 Understanding Time Complexity
3.4 Techniques in Searching
3.5 Principles of Sorting
3.6 wo Pointers Technique
3.7 Diving into Recursion
3.8 Summary
3.9 Keywords
3.10 Self-Assessment Questions
3.11 Case Study
3.13 Reference
3.1 Dive into Strings
Strings in Python are sequences of characters, making them a
subset of the broader sequence data types in the language,
which also include lists and tuples. Being sequences, strings
support operations that are applicable to all sequence data
types.
Indexing: Each character in a string has an associated
●
index, starting from 0 for the first character.
Example: In the string "Python", the character "P"
●
has the index 0, while "n" has the index 5.
Slicing: This operation allows us to extract a portion of the
●
string by specifying the start and end indices.
Example: "Python"[1:4] would return "yth".
●
3.1.1 Common String Methods and Operations
Python's standard library is equipped with numerous methods
and operations that facilitate easy string manipulation. Some of
the most commonly used methods include:
len() function: Returns the length of the string.
●
Example: len("Python") returns 6.
●
str.upper() and str.lower(): Convert a string to uppercase
●
or lowercase, respectively.
str.split(delimiter): Splits a string into a list of substrings
●
based on a specified delimiter.
Example: "Hello, World!".split(",") would return
●
['Hello', ' World!'].
str.replace(old, new): Replaces occurrences of a substring
●
with another.
str.startswith(prefix) and str.endswith(suffix): Check if a
●
string starts or ends with the specified prefix or suffix.
3.1.2 String Formatting and Interpolation
String formatting is a powerful feature that allows for the
creation of strings by embedding variables and expressions
within them.
Using %: This is an older method, where placeholders in
●
the string are replaced by values.
Example: "Hello %s" % ("World") returns "Hello
●
World".
str.format(): A more modern approach, offering
●
enhanced readability and functionality.
Example: "Hello {name}".format(name="World")
●
would yield "Hello World".
F-strings (Python 3.6+): A concise way of embedding
●
expressions inside string literals.
Example: name = "World"; f"Hello {name}" returns
●
"Hello World".
3.1.3 String Manipulation Challenges
Palindrome Check: Write a function that checks if a given
●
string is a palindrome (reads the same forwards and
backwards).
Word Count: Create a function that takes a string of text
●
and returns the count of words.
Caesar Cipher: Implement a function that encrypts a given
●
string using the Caesar cipher technique.
String Reversal: Write a program that reverses the
●
individual words in a sentence but maintains their original
order.
3.2 Delving Deeper into Data Structures
Python, a versatile and high-level programming language, offers
a variety of built-in data structures that enable developers to
organise and manipulate data efficiently. In the realm of Python,
understanding these data structures is crucial, especially for
complex applications. Let's delve deeper into some of these
pivotal data structures.
3.2.1 Lists: Methods and Manipulation
A list is a mutable, ordered sequence of elements. Each
element inside a list is referred to as an item.
Methods:
●
append(item): Adds an item to the end of the list.
●
remove(item): Removes the first occurrence of a
●
value.
insert(index, item): Inserts an item at a specified
●
index.
pop(index=-1): Removes and returns the item at the
●
specified index.
sort(): Sorts the list in ascending order.
●
reverse(): Reverses the order of the list.
●
Manipulation: One can utilise loops, slicing, and various
●
built-in functions to manipulate lists to suit specific
requirements.
Tuples: When and Why?
Definition: A tuple is an immutable, ordered sequence of
●
elements.
When and Why to Use:
●
Immutable Data: When you want to ensure that
●
data doesn't change inadvertently, use a tuple.
Data Integrity: Tuples can be used as keys in
●
dictionaries, which lists cannot.
Performance: Accessing elements in tuples can be
●
slightly faster than in lists because of their
immutable nature.
Readable: Using tuples can sometimes make the
●
code more readable, signifying that the data should
not be altered.
3.2.2 Dictionaries: Key-Value Storage
A dictionary is an unordered collection of data stored in a key-
value pair format.
Characteristics:
●
Unordered: The items in dictionaries do not have a
●
predefined order.
Mutable: One can add, remove, and modify
●
dictionary entries.
Unique Keys: Each key in a dictionary must be
●
unique.
Common Methods:
●
get(key): Retrieves the value for a given key without
●
raising an error if the key doesn't exist.
keys(): Returns a list of all the keys.
●
values(): Returns a list of all the values.
●
items(): Returns a list of tuples, each containing a
●
key-value pair.
3.2.3 Sets: Unordered and Unique
A set is an unordered collection of unique elements.
Characteristics:
●
Unordered: Sets do not maintain the order of
●
elements.
Unique Elements: Any duplicate values are
●
automatically removed.
Common Uses:
●
Membership Testing: Quickly determining if an
●
element is present.
Removing Duplicates: Quickly eliminating duplicate
●
values from a list.
Set Operations: Supports mathematical operations
●
like union, intersection, difference, etc.
3.2.4 Choosing the Right Data Structure: A Comparative
Analysis
The choice of data structure often determines the efficiency
and readability of your program.
Consider Memory: Lists and tuples consume relatively
●
more memory than sets and dictionaries due to their
internal storage mechanisms.
Consider Operation Efficiency: If you frequently need to
●
check whether an item exists, a set or dictionary might be
more efficient than a list or tuple because of their
underlying hashing mechanism.
Maintainability & Readability: For complex applications,
●
using the right data structure can make the code more
understandable and maintainable. For instance, if you
have a collection of different attributes related to an
object, a dictionary might be more appropriate than a list
of lists.
3.3 Understanding Time Complexity
What is Time Complexity? Time complexity is a measure that
describes the amount of time an algorithm takes to complete
as a function of the length of the input. It provides an upper
bound on the running time of an operation in terms of the size
of the input. By evaluating time complexity, developers can
predict how the performance of an algorithm scales, i.e., how
execution time grows as the input size increases. This
understanding is crucial when choosing between multiple
algorithms to solve a problem, especially when dealing with
large datasets.
3.3.1 Big O Notation Explained: Big O notation is a
mathematical notation used in computer science to describe
the performance or complexity of an algorithm. It characterises
functions according to their growth rates, allowing developers
to quantify an algorithm's efficiency.
O(1): Constant Time - An algorithm is said to run in
●
constant time if its time complexity remains constant
regardless of the input size. An example is accessing an
array element by its index.
O(n): Linear Time - An algorithm has a linear time
●
complexity if its running time increases linearly with the
size of the input. For instance, searching for an element in
an unsorted list.
O(log n): Logarithmic Time - Algorithms with logarithmic
●
time complexity often cut the problem in half (or by some
factor) with each step. Binary search is a common
example.
O(n^2): Quadratic Time - Algorithms that have nested
●
loops often fall into this category, such as basic sorting
algorithms like bubble sort.
It's worth noting that Big O provides an upper bound, so when
we say an algorithm is O(n), it doesn’t mean it will always take
n steps, but rather it will not exceed n steps.
3.3.2 Analysing Common Python Operations:
Python, being a high-level language, offers various built-in
operations. Understanding their time complexities can be
beneficial when writing efficient code:
List Operations:
●
Access (e.g., list[i]): O(1)
●
Append (e.g., list.append(item)): O(1) average, but
●
can be O(n) in worst case
Insert (e.g., list.insert(i, item)): O(n)
●
Remove (e.g., list.remove(item)): O(n)
●
Search (e.g., item in list): O(n)
●
Dictionary Operations:
●
Access (e.g., dict[key]): O(1) average, but can be O(n)
●
in worst case
Insertion & Deletion (e.g., dict[key] = value, del
●
dict[key]): O(1) average, but can be O(n) in worst
case
Search (e.g., key in dict): O(1) average, but can be
●
O(n) in worst case
String Operations:
●
Access: O(1)
●
Concatenation: O(n)
●
Search: O(n)
●
3.3.3 Optimising Code for Better Performance:
Performance optimization is an integral part of software
development. By understanding time complexity and being
aware of the underlying costs of Python operations, one can
write more efficient code:
Choose the Right Data Structures: Depending on the
●
operations you will perform frequently, select the most
suitable data structure. For instance, dictionaries are
often faster for lookups compared to lists.
Avoid Nested Loops: If possible, reduce the use of nested
●
loops as they can quickly escalate the time complexity of
your code.
Leverage Built-in Functions: Python's built-in functions
●
and libraries, like sorted(), are usually optimised for
performance.
Profile Your Code: Use Python's built-in cProfile module
●
or other profiling tools to identify bottlenecks in your
code. This can guide optimization efforts.
Be Cautious with Recursion: Recursive functions can lead
●
to exponential time complexities if not implemented
carefully. Always understand the time complexity before
opting for a recursive solution.
3.4 Techniques in Searching
Searching is a fundamental operation in computer science, and
there are multiple techniques to find a particular element in a
list or array. Below we shall discuss two primary search
techniques: Linear Search and Binary Search.
1. Linear Search: Basics and Implementation
Linear search, also known as sequential search, involves
checking each element in the list sequentially until the desired
element is found or the list ends.
Characteristics:
It is straightforward and intuitive.
●
It doesn’t require any prior sorting of the list.
●
It is not the most efficient method, especially for large
●
lists.
Steps in Linear Search:
1. Start from the first element of the list.
2. Compare the element with the desired value.
3. If the element matches the desired value, return its index.
4. If not, move to the next element.
5. Repeat the process until the element is found or the end
of the list is reached.
Implementation in Python:
def linear_search(arr, x): for i in range(len(arr)): if arr[i] == x:
return i return -1
2. Binary Search: Concept and Algorithm
Binary search operates by dividing a sorted list into two halves
and determining which half the desired value might be in. This
division process continues until the value is found or the size of
the subdivided list becomes zero.
Characteristics:
It is more efficient than linear search for larger, sorted
●
lists.
It requires the list to be sorted beforehand.
●
It reduces the problem size by half with each step.
●
Steps in Binary Search:
1. Determine the middle element of the list.
2. If the middle element matches the desired value, return
its index.
3. If the middle element is less than the desired value,
repeat the search with the second half of the list.
4. If the middle element is greater than the desired value,
repeat the search with the first half of the list.
5. Continue the process until the element is found or the
sub-list becomes empty.
Implementation in Python:
def binary_search(arr, x): low, high = 0, len(arr) - 1 while low <=
high: mid = (low + high) // 2 if arr[mid] == x: return mid elif
arr[mid] < x: low = mid + 1 else: high = mid - 1 return -1
3.5 Principles of Sorting
Sorting is an essential operation in computer science and
software engineering. It deals with the arrangement of data in
a specific order, either ascending or descending. The process of
sorting can have significant implications for searching, data
analysis, and other operations that require ordered data. The
efficiency and accuracy of sorting algorithms can significantly
influence the performance of software applications.
3.5.1 Bubble, Selection, and Insertion Sort
These are elementary sorting algorithms that every
programmer should be familiar with. They are straightforward
and intuitive but may not be the most efficient for large
datasets.
Bubble Sort:
●
It repeatedly steps through the list, compares
●
adjacent elements, and swaps them if they are in
the wrong order.
This process is repeated until no swaps are needed,
●
indicating the list is sorted.
It's named so because smaller elements "bubble" to
●
the top of the list.
Selection Sort:
●
The main idea behind this algorithm is to divide the
●
list into a sorted and an unsorted region.
The algorithm repeatedly selects the smallest (or
●
largest, depending on the sorting order) element
from the unsorted region and swaps it with the first
unsorted element, effectively adding it to the sorted
region.
Insertion Sort:
●
It builds the final sorted array one element at a time.
●
It takes elements from the input list one-by-one and
●
inserts them into their correct position in a new
sorted list.
With each new element inserted, the sorted list
●
becomes one element larger.
3.5.2 Merge Sort and Quicksort: Divide and Conquer
Divide and conquer is a fundamental algorithmic technique
wherein a problem is divided into smaller subproblems that are
solved individually and then combined to solve the original
problem.
Merge Sort:
●
The list is recursively divided into two halves until it
●
can no longer be divided.
Then, the two halves are merged together in a
●
sorted manner.
The merging process involves looking at each list
●
and picking the smallest element from the lists' front
until both lists are empty.
Quick Sort:
●
A "pivot" element is selected from the array, and the
●
other elements are partitioned into two sub-arrays,
according to whether they are less than or greater
than the pivot.
The sub-arrays are then sorted recursively.
●
Although Quicksort can perform faster in practice,
●
its worst-case performance can be quadratic, unlike
Merge Sort, which always performs in linearithmic
time.
3.5.3 Comparing and Contrasting Different Sorting Methods
While all sorting algorithms aim to achieve the same goal—
ordering a list of elements—there are significant differences in
their performance, simplicity, and applicability.
Efficiency:
●
Bubble, Selection, and Insertion Sort: Typically have
●
worst-case and average-case time complexities of
O(n2). Suitable for small datasets but inefficient for
larger ones.
Merge Sort: Has a worst-case time complexity of
●
O(nlogn). It's more efficient than the previous
methods for larger datasets but may require more
space.
Quick Sort: Typically has an average-case time
●
complexity of O(nlogn), but a worst-case of O(n2).
However, with good pivot selection, it can
outperform Merge Sort in practice.
Stability:
●
A sorting algorithm is stable if the relative order of
●
equal data elements remains unchanged after
sorting.
Bubble and Insertion Sort are stable by nature.
●
Merge Sort can be stable with careful
●
implementation.
Quick Sort is typically unstable, but it can be made
●
stable with additional effort.
Memory Usage:
●
Bubble, Selection, and Insertion Sort: Generally
●
require constant extra space, O(1).
Merge Sort: Requires O(n) extra space for the
●
merging process.
Quick Sort: Typically requires O(logn) space for
●
recursion, making it more memory efficient than
Merge Sort.
3.6 Two Pointers Technique
Two pointers is a technique that can be employed on arrays or
linked lists to solve certain types of problems more efficiently.
Essentially, instead of using a single variable to traverse the
data structure, this method employs two pointers, often called
left and right or start and end. These pointers move towards,
away, or in tandem with each other depending on the nature of
the problem. This technique often aids in reducing time
complexity, especially in cases where a naïve approach might
involve nested loops.
Key Aspects:
Initialization: Both pointers are initialised depending on
●
the problem. For example, in some scenarios, both might
start from the beginning, while in others, one might start
from the beginning and the other from the end.
Movement: Pointers can move at the same speed, or one
●
might remain stationary while the other moves, or they
might move in opposite directions. The exact movement
will be guided by the problem requirements.
3.6.1 Applications: Array and List Problems
There are several classic problems where the two-pointer
technique is particularly handy:
Array Sum Problems: For instance, given a sorted array
●
and a target sum, one could find a pair of numbers in the
array that add up to the target. Start with one pointer at
the beginning and one at the end, and move them toward
each other until the sum is found or pointers cross.
Palindrome Check: One pointer begins at the start and
●
the other at the end. Both move towards the centre,
comparing characters for mismatches.
Cycle Detection in Linked Lists: The "Floyd's Cycle-Finding
●
Algorithm" or "Tortoise and the Hare" method uses two
pointers moving at different speeds to detect cycles.
Removing Duplicates: In a sorted array, two pointers can
●
help efficiently remove duplicates by maintaining one
pointer for the current unique element and another to
scan ahead.
3.6.2 Challenges and Solutions using Two Pointers
Challenges:
Determining Movement: One of the key challenges is to
●
determine how and when each pointer should move. This
often requires a deep understanding of the problem's
constraints and desired outcome.
Out of Bounds: Especially in arrays, one must be careful
●
to ensure that neither pointer goes out of the array's
bounds.
Maintaining State: Sometimes, auxiliary variables may be
●
needed to maintain the state or intermediate results
while pointers traverse the array or list.
Solutions:
Dry Run with Examples: Before jumping to code, it's often
●
beneficial to dry run the algorithm using a simple example.
This helps in visualising pointer movement.
Boundary Checks: Always ensure boundary conditions are
●
checked before accessing an element using a pointer.
Iterative Refinement: Start with a brute force solution,
●
understand its inefficiencies, and then refine using two
pointers. This helps in understanding the specific areas
where the two-pointer technique can add value.
3.7 Diving into Recursion
Recursion, in computer science, is a method of solving
problems where a function calls itself as a subroutine. This
enables the function to be repeated several times, as it can call
itself during its execution. Conceptually, recursion can be
understood by visualising a set of nested boxes or the Russian
Matryoshka dolls, where one is encapsulated within another.
Base Case: The base case is the terminating scenario in
●
recursion that does not use recursion to produce an
answer. This scenario is essential, for without it, the
function would call itself indefinitely. The base case gives
us the straightforward, non-recursive portion of the
problem and provides an exit route from our recursive
function.
Recursive Case: The recursive case is the portion of the
●
problem that is solved by recursively calling the function
to operate on a subset of the input. This part breaks down
the larger problem into smaller, more manageable parts.
3.7.1 Common Recursive Patterns in Python
In Python, certain recursive patterns emerge frequently.
Recognizing these patterns can make it easier to design
recursive solutions:
1. Divide and Conquer: This involves dividing the problem
into smaller subproblems and solving each subproblem.
Merge sort and quicksort are classic examples.
2. Multiple Recursive Calls: Some problems require more
than one recursive call. For instance, the Fibonacci
sequence involves two recursive calls for each non-base
case number.
3. Accumulators: Often, a recursive function requires some
sort of running total or accumulated value to be passed
from one call to another. This can be achieved using an
accumulator parameter.
4. Nested Recursion: In this pattern, a function would not
just call itself, but it would pass a recursive call as an
argument. It's a less common form but can be found in
certain mathematical functions.
3.7.2 Recursion vs Iteration: Strengths and Weaknesses
Both recursion and iteration are fundamental techniques in
computer science, and they often can be used to solve the
same problem. However, they have their distinct characteristics:
Strengths of Recursion:
●
Simplicity: Recursive solutions can often be more
●
straightforward and more natural to write than
iterative ones.
Natural Fit: Some problems, like tree traversals,
●
naturally fit a recursive mould.
Divide and Conquer: Recursion inherently supports
●
the divide-and-conquer strategy.
Weaknesses of Recursion:
●
Overhead: Each recursive call adds a new layer to
●
the system's call stack, which can lead to a stack
overflow in languages/environments where stack
space is limited.
Efficiency: Recursive solutions, especially those
●
without tail recursion optimization, can be less
efficient than iterative counterparts.
Strengths of Iteration:
●
Space Efficiency: Iterative solutions use constant
●
space, as they don’t have the overhead of multiple
function calls.
Potentially Faster: Without the overhead of
●
function calls, iterative solutions can be quicker.
Weaknesses of Iteration:
●
Complexity: For some problems, iterative solutions
●
can become very complex, whereas a recursive
approach might be more transparent.
3.7.3 Practical Examples: Factorial, Fibonacci, and Beyond
1. Factorial: The factorial of a number n (denoted as n!) is
the product of all positive integers less than or equal to n.
Using recursion:
def factorial(n): if n == 0: # Base case return 1 else: #
Recursive case return n * factorial(n - 1)
2. Fibonacci: The Fibonacci sequence is a series of numbers
where a number is the sum of the two preceding ones.
Using recursion:
def fibonacci(n): if n <= 1: # Base case for 0 and 1 return n
else: # Recursive case return fibonacci(n - 1) + fibonacci(n
- 2)
3. Beyond: Recursion can also be used for more complex
problems like:
Parsing nested structures.
●
Solving puzzles like the Tower of Hanoi.
●
Algorithms like tree and graph traversals (Depth-first
●
search, Breadth-first search).
3.8 Summary
❖ The foundational principles governing the logic and
structure of programming, including the sequence of
execution, conditional statements, and loops.
❖ Strings are sequences of characters, while data structures
like lists, dictionaries, and tuples allow for the organised
storage and manipulation of data in various ways.
❖ A measure of the amount of time an algorithm takes to
complete based on the length of the input, typically
expressed using Big O notation.
❖ The process of locating specific data or information within
a dataset. Common algorithms include linear search and
binary search.
❖ The method of arranging data in a particular order
(ascending or descending). Examples of sorting algorithms
are Bubble Sort, Merge Sort, and Quick Sort.
❖ Two pointers is a technique for scanning arrays or lists,
often from both ends. Recursion involves a function
calling itself to solve smaller instances of a problem.
3.9 Keywords
Algorithmic Thinking: An algorithm is a step-by-step
●
procedure or a set of rules to be followed to perform a
specific task or solve a particular problem. In the realm of
programming, understanding algorithmic thinking means
you can break down problems logically and derive
effective solutions for them.
String Interpolation: String interpolation is a method of
●
embedding variable values directly into a string. In Python,
this can be done using f-strings, where you can include
variable names within a string prefixed by f and enclosed
in curly braces {}. For example, f"My name is {name}".
Key-Value Pair: In Python, a dictionary is a mutable,
●
unordered collection of items. Each item is stored as a
key-value pair. Keys must be unique, and they can be
used to retrieve the corresponding values. Dictionaries
offer a way to store data without relying on indexing.
Big O Notation: Big O notation, symbolised as O, is a
●
mathematical notation used in complexity analysis to
describe the performance or complexity of an algorithm.
It essentially provides an upper bound on the running
time of an operation in the worst-case scenario. For
instance, O(n) denotes linear time complexity.
Binary Search: Binary search is a search algorithm that
●
finds the position of a target value within a sorted array or
list. It's much more efficient than linear search, as it
continuously divides the list in half until the target value is
found or until the entire list has been searched. Because
of this divide-and-conquer approach, its time complexity
is O(logn),termed logarithmic time.
Recursion: A recursive function is one that calls itself in
●
order to break down a problem into smaller instances. It
generally has two parts: a base case (or cases) that specify
conditions under which the function does not call itself,
ensuring an exit point, and a recursive case where the
function does call itself, working towards reaching the
base case.
3.10 Self-Assessment Questions
1. How would you differentiate between a tuple and a list in
Python, both in terms of definition and use-cases?
2. What is the primary difference between linear search and
binary search in terms of their operational methodology?
3. Which sorting algorithm would be most efficient for a
nearly sorted list: Bubble Sort, Quick Sort, or Insertion
Sort?
4. What do we mean by "time complexity" and why is the
Big O notation significant in analysing an algorithm's
efficiency?
5. How does the two-pointers technique optimise solutions
in certain array or list-based problems?
3.11 Case Study
Title: Streamlining Hospital Management using Python
Introduction:
In 2020, the "Sunrise HealthCare" hospital in Bengaluru was
struggling with manual methods of maintaining patient records,
scheduling doctor appointments, and managing billing. They
relied heavily on paper-based records, leading to frequent
mishaps like misplaced files, erroneous data entries, and
redundant record-keeping.
Recognizing the increasing inefficiencies and potential for
improvement, a group of BCA students from a local university
proposed an automated solution: a Hospital Management
System (HMS) developed using Python. Python was chosen for
its simplicity, versatility, and a vast array of libraries suitable for
the task.
Background:
The team began by creating a detailed requirement analysis,
interacting with hospital staff, doctors, and administrative
personnel. They identified the core modules needed: Patient
Registration, Appointment Scheduling, Billing, and Medical
Records Management. The Django framework, known for rapid
development and clean design, was chosen to develop the
web-based interface, while SQLite served as the backend
database due to its lightweight and serverless nature.
Within three months, the system was up and running. Key
highlights included:
1. Automated Patient Registration: Patients could register
online, reducing wait times and administrative overhead.
2. Efficient Scheduling: Doctors could view and manage their
appointments, with automatic notifications for any
changes or cancellations.
3. Digital Record Keeping: Gone were the days of misplaced
files; everything was stored digitally, ensuring easy
retrieval and backups.
4. Automated Billing: Bills were generated with a few clicks,
ensuring accuracy and reducing manual calculation errors.
Post-deployment, the hospital witnessed a 60% reduction in
administrative tasks, a 40% increase in patient satisfaction due
to reduced wait times, and a 30% increase in daily patient
handling capacity. The success of this project not only
demonstrated the power of Python in real-world applications
but also showcased the potential of BCA students to make a
tangible impact in the community.
Questions:
1. Why was Python chosen as the primary language for
developing the Hospital Management System?
2. How did the implementation of the HMS impact patient
satisfaction at "Sunrise HealthCare"?
3. Which Python framework was used to develop the web-
based interface of the system, and why?
3.12 References
1. "Python Crash Course" by Eric Matthes
2. "Fluent Python: Clear, Concise, and Effective
Programming" by Luciano Ramalho
3. "Data Structures and Algorithms in Python" by Michael T.
Goodrich, Roberto Tamassia, and Michael H. Goldwasser
4. "Introduction to the Design and Analysis of Algorithms" by
Anany Levitin
5. "Python Algorithms" by Magnus Lie Hetland


---

# M4: NumPy & Pandas

## Key Topics
- Numpy
- Arrays
- Pandas
- Dataframe
- Series
- Data Manipulation
- Grouping
- Pivot
- Time Series
- Indexing

## Complete Content

Course: MScDS
Python Programming
Module: 4
Learning Objectives:
1. Understand and Differentiate Data Structures
2. Master Data Manipulation Techniques
3. Apply Statistical and Mathematical Computations
4. Handle Real-World Data
5. Visualise and Analyze Data
6. Optimise and Adhere to Best Practices
Structure:
4.1 What is Data Science?
4.2 Getting Started with NumPy
4.3 NumPy Array Operations
4.4 Advanced NumPy Features
4.5 NumPy Applications in Data Science
4.6 Introduction to Pandas
4.7 Data Manipulation with Pandas
4.8 Advanced Pandas Features
4.9 Real-World Applications with Pandas
4.10 Summary
4.11 Keywords
4.12 Self-Assessment Questions
4.13 Case Study
4.14 Reference
4.1 What is Data Science?
Data Science is a multidisciplinary field that utilises scientific
methods, processes, algorithms, and systems to extract insights
and knowledge from structured and unstructured data. The
growing volume of data being generated by businesses, social
media, scientific labs, and countless other sources has highlighted
the need for professionals who can transform this data into
actionable insights.
Key Components of Data Science:
Data Collection: Accumulating raw data from various
●
sources.
Data Cleaning: Ensuring the quality of data by removing
●
inaccuracies and inconsistencies.
Data Exploration: Understanding the nature of data and its
●
underlying patterns using statistics and visualisation.
Model Building: Applying machine learning algorithms to
●
predict future trends or make decisions.
Data Visualization: Presenting the insights gained from the
●
data in a clear and comprehensible manner.
4.1.1 Why Python for Data Science?
Python has rapidly become one of the most popular programming
languages for Data Science. Here's why:
Rich Library Ecosystem: Python offers a multitude of
●
libraries specifically tailored for Data Science. Some of these
include:
Pandas for data manipulation.
●
NumPy for numerical computing.
●
Matplotlib and Seaborn for data visualisation.
●
Scikit-learn for machine learning.
●
TensorFlow and PyTorch for deep learning.
●
Community Support: Given its popularity, Python has a vast
●
global community. This ensures that new tools and libraries
are consistently being developed, and help is readily
available for emerging Data Scientists.
Interoperability: Python can easily integrate with other
●
languages like C, C++, and Java, making it suitable for diverse
Data Science tasks.
Platform Independent: Python can run on various platforms,
●
including Windows, macOS, and Linux, which ensures wide
accessibility.
4.2 Getting Started with NumPy
NumPy, which stands for Numerical Python, is a fundamental
package for performing mathematical and logical operations in
Python. It provides support for arrays (including multidimensional
arrays), as well as an assortment of mathematical functions to
operate on these arrays. With NumPy, mathematical and logical
operations on arrays can be executed in a concise and efficient
manner. Beyond the capability to store and manage data, NumPy
is pivotal in various scientific computing tasks including linear
algebra, statistical operations, and Fourier analysis.
4.2.1 Installing NumPy
To install NumPy, it is recommended to use the pip tool, which is
the package manager for Python packages. Following these steps
will ensure a smooth installation:
1. First, ensure that you have Python and pip already installed
on your system.
2. Open your command line or terminal.
3. Enter the following command:
pip install numpy
4. Wait for the installation to complete. Once done, you can
verify the installation by typing python in your terminal,
then:
import numpy as np print(np.__version__)
This will print the version of NumPy that you've installed.
4.2.2 Basic NumPy Array Structures
Arrays are the primary data structures provided by NumPy. An
array is a grid of values, all of the same type, and is indexed by a
tuple of non-negative integers. The number of dimensions and
items in an array is defined by its shape, which is a tuple of N
positive integers that specify the number of items in each
dimension.
1-Dimensional Array (Vector):
●
import numpy as np arr = np.array([1, 2, 3, 4])
2-Dimensional Array (Matrix):
●
arr_2d = np.array([[1, 2], [3, 4], [5, 6]])
3-Dimensional Array:
●
arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
Attributes of an array:
ndim: displays the dimension of the array.
●
shape: returns a tuple indicating the size of each dimension.
●
size: returns the total number of elements in the array.
●
dtype: returns the type of the elements in the array.
●
For instance, for arr_2d above:
print(arr_2d.ndim) # Output: 2 print(arr_2d.shape) # Output: (3, 2)
print(arr_2d.size) # Output: 6 print(arr_2d.dtype) # Output: int32
(or a similar integer type)
4.3 NumPy Array Operations
4.3.1 Creating Arrays
1D Array: This is a linear array where elements are arranged
●
in a single line.
import numpy as np array_1d = np.array([1, 2, 3, 4])
2D Array (Matrix): This is a two-dimensional structure
●
where elements are arranged in rows and columns.
array_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
Array of Zeros and Ones: Useful for initialising arrays.
●
zeros_array = np.zeros((2, 3)) ones_array = np.ones((3, 2))
Range and Linspace: Create arrays with regularly
●
incrementing values.
range_array = np.arange(0, 10, 2) linspace_array =
np.linspace(0, 10, 5)
4.3.2 Array Indexing and Slicing
Array Indexing: Allows us to retrieve or set a specific
●
element (or set of elements) from an array.
element = array_1d[2] # Retrieves the third element.
Array Slicing: Enables retrieval of a sub-array or specific
●
sections.
sub_array = array_2d[1:, 1:3] # Retrieves the sub-array
consisting of the last two rows and the last two columns.
4.3.3 Array Shape and Reshaping
Shape: Reveals the dimension of the array. It returns a tuple
●
representing the dimensions.
shape = array_2d.shape # (3, 3) for our earlier 2D array.
Reshape: Allows changing the dimensions of the given array
●
without changing its data.
reshaped_array = array_1d.reshape(2, 2)
4.3.4 Mathematical Operations on Arrays
NumPy supports a wide range of mathematical operations, which
can be performed element-wise on arrays.
Element-wise Operations: Operations that are performed
●
on each element of the array.
sum_arrays = array_1d + array_1d product_array = array_1d
* 2
Matrix Multiplication: Use the dot function or the @
●
operator in Python 3.5+.
matrix_product = array_2d @ array_2d
Statistical Operations: Functions like mean, median, and std
●
are available.
mean_value = np.mean(array_2d)
4.3.5 Broadcasting in NumPy
Broadcasting refers to NumPy's ability to perform operations on
arrays of different shapes in a way that makes sense.
Concept: For instance, if you add a scalar to a matrix, NumPy
●
will "broadcast" this scalar to match the shape of the matrix
so the operation can be carried out element-wise.
broadcasted_sum = array_2d + 1 # Adds 1 to each element
of array_2d.
Rules: For broadcasting to work, the dimensions of the
●
arrays should be compatible. They are compatible if:
1. They are equal.
2. One of them is 1.
4.4 Advanced NumPy Features
4.4.1 Statistical Functions in NumPy
NumPy provides a comprehensive set of statistical functions that
aid in the analysis of numerical data. These functions are
instrumental when you wish to compute measures of central
tendency, dispersion, and shape of a dataset.
Measures of Central Tendency:
●
numpy.mean(): Computes the arithmetic average of
●
array elements.
numpy.median(): Gives the middle value of an array.
●
numpy.mode(): Provides the value that appears most
●
frequently in an array.
Measures of Dispersion:
●
numpy.std(): Computes the standard deviation.
●
numpy.var(): Computes variance of array elements.
●
Correlation and Covariance:
●
numpy.corrcoef(): Returns correlation coefficient of
●
array elements.
numpy.cov(): Determines covariance matrix.
●
4.4.2 Linear Algebra Operations
For professionals working in domains such as data science or
machine learning, understanding linear algebra is crucial. NumPy
provides a module named numpy.linalg for handling linear
algebra operations.
Matrix Operations:
●
numpy.dot(): Computes dot product of two arrays.
●
numpy.cross(): Computes the cross product.
●
numpy.inner(): Returns the inner product of two
●
arrays.
numpy.outer(): Computes the outer product.
●
Decompositions:
●
numpy.linalg.eig(): Computes eigenvalues and right
●
eigenvectors.
numpy.linalg.svd(): Singular Value Decomposition.
●
Matrix Solvers:
●
numpy.linalg.inv(): Computes the multiplicative
●
inverse of a matrix.
numpy.linalg.solve(): Solves a linear matrix equation.
●
4.4.3 Random Number Generation
Generating random numbers plays a crucial role, especially in
simulations, cryptography, and machine learning. NumPy's
numpy.random module serves this purpose efficiently.
numpy.random.rand(): Returns random values in a given
●
shape.
numpy.random.randn(): Returns a sample (or samples) from
●
the “standard normal” distribution.
numpy.random.randint(): Returns random integers from a
●
specified range.
numpy.random.choice(): Generates a random sample from
●
a given 1-D array.
4.4.4 Array Manipulation Routines
Manipulating arrays to change their structure, shape, or sequence
is a recurrent requirement. NumPy presents several functions to
facilitate such operations.
Changing Shape:
●
numpy.reshape(): Provides a new shape to an array
●
without changing its data.
numpy.ravel(): Returns a flattened array.
●
Transpose-like Operations:
●
numpy.transpose(): Permutes the dimensions of an
●
array.
numpy.rollaxis(): Rolls the specified axis backwards.
●
Splitting Arrays:
●
numpy.hsplit(): Splits an array into multiple sub-arrays
●
horizontally .
numpy.vsplit(): Splits an array into multiple sub-arrays
●
vertically.
Combining Arrays:
●
numpy.concatenate(): Joins two or more arrays along
●
an existing axis.
numpy.hstack(): Stacks arrays in sequence horizontally.
●
numpy.vstack(): Stacks arrays in sequence vertically.
●
4.5 NumPy Applications in Data Science
NumPy, or Numerical Python, is an integral library for numerical
operations in Python. Its centrality to data science can be
attributed to various factors:
Efficiency: NumPy arrays are more efficient than Python's
●
built-in list data structure.
Functionality: Offers a wide range of mathematical
●
operations and functions.
Interoperability: Provides seamless integration with other
●
key libraries like pandas, Matplotlib, and SciPy.
4.5.1 Data Transformation with NumPy
Data transformation is the process of converting data from one
format or structure into another. NumPy provides numerous
utilities for this:
Array Creation and Reshaping:
●
Create arrays using functions like numpy.array(),
●
numpy.zeros(), numpy.ones(), and more.
Reshape arrays using reshape() to change the number
●
of dimensions or the size along each dimension.
Data Aggregation:
●
Compute statistics like mean, median, and standard
●
deviation using numpy.mean(), numpy.median(), and
numpy.std() respectively.
Element-wise Operations:
●
Perform operations like addition, subtraction, and
●
multiplication on each element of the array without
writing explicit loops.
Filtering and Subsetting:
●
Use boolean indexing to filter or subset arrays based
●
on conditions.
4.5.2 Performance Benefits and Speed Comparisons
NumPy's performance advantages over traditional Python lists
and loops are noteworthy:
Memory Efficiency: NumPy arrays use contiguous blocks of
●
memory, making data access faster and more cache-friendly.
Optimised Operations: Under-the-hood, NumPy's
●
operations are implemented in C and Fortran, yielding
significant speed advantages.
Broadcasting: Allows users to perform arithmetic operations
●
on arrays of different shapes, making code both concise and
fast.
For example: Comparing the time taken to square a list of
numbers using a Python loop vs. NumPy would reveal that
the latter is exponentially faster.
4.5.3 Integration of NumPy with Other Libraries
One of NumPy’s greatest strengths is how well it integrates with
other key Python libraries:
pandas: The backbone of pandas, the DataFrame, is built on
●
top of the NumPy array. This allows for seamless data
manipulation and analysis.
Matplotlib: NumPy arrays can be easily plotted using
●
Matplotlib, providing a simple way to visualise data.
SciPy: This library, used for more advanced mathematical
●
and statistical operations, builds upon NumPy's capabilities,
making the combination of NumPy and SciPy a powerful tool
for scientific computing.
Scikit-learn: For machine learning tasks, Scikit-learn uses
●
NumPy arrays as the primary data structure for input and
output.
4.6 Introduction to Pandas
Pandas is a powerful open-source data analysis and manipulation
library for Python. Developed by Wes McKinney in 2008, its name
is derived from the term "panel data", an econometrics term for
multidimensional structured datasets. Over the years, Pandas has
become a cornerstone in the Python data science ecosystem,
providing data structures and functionalities essential for data
cleaning, visualisation, and statistical analysis.
Advantages of using Pandas:
Efficiency: It allows for fast data cleaning and preparation.
●
Flexibility: Provides rich, high-level data structures and
●
functions designed to make real-world data analysis
substantially easier.
Compatibility: Can read from a wide variety of file formats
●
like CSV, Excel, SQL databases, and more.
4.6.1 Installing Pandas
Before diving into data manipulation and exploration with Pandas,
you first need to install it. For Python developers in India and
around the world, the recommended way to install Pandas is
through the Python package manager, pip.
To install Pandas, execute the following command in your
terminal or command prompt:
pip install pandas
This command fetches the latest version of the Pandas library and
install it for use with your Python environment. Ensure that you
have an active internet connection for this process.
4.6.2 Key Data Structures: Series and DataFrame
Pandas provides two primary data structures that are central to
its functionality: Series and DataFrame.
Series:
●
A one-dimensional labelled array capable of holding
●
any data type (e.g., integers, strings, floats, objects).
Can be thought of as a column in a spreadsheet or a
●
single list with labels (or indices).
Example:
●
import pandas as pd s = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c',
'd', 'e'])
DataFrame:
●
A two-dimensional labelled data structure with
●
columns that can be of different types.
Similar to a spreadsheet or a SQL table, or a dictionary
●
of Series objects.
It accepts various kinds of input such as dictionaries,
●
Series, arrays, and even other DataFrames.
Example:
●
import pandas as pd data = {'Name': ['John', 'Anna',
'Mike'], 'Age': [28, 22, 32], 'City': ['New Delhi', 'Mumbai',
'Bengaluru']} df = pd.DataFrame(data)
Understanding these structures is foundational to
harnessing the full power of Pandas. They make it possible
to easily manipulate large datasets, perform aggregations,
slice data, and more, all in a Pythonic way.
4.7 Data Manipulation with Pandas
Pandas is an open-source Python library that provides versatile
tools for data analysis. Among its foundational structures are the
Series and DataFrame, which facilitate an array of operations on
data. Here's a comprehensive review of the key facets:
Loading Data into DataFrames
●
pandas.read_csv(): This function is used to read
●
comma-separated values (CSV) files into a DataFrame.
It's one of the most commonly used methods due to
the ubiquity of CSV files in data science.
pandas.read_excel(): Allows users to read Excel files
●
(both .xls and .xlsx formats).
pandas.read_sql(): Used for reading SQL query results
●
directly into a DataFrame.
Other methods like read_html, read_json, and
●
read_parquet provide additional file format
compatibility.
Basic DataFrame Operations (Selection, Indexing, Slicing)
●
Selection: To select columns, we can use bracket
●
notation (df['ColumnName']) or dot notation
(df.ColumnName), with the latter being more
restrictive in terms of column name formats.
Indexing: Setting an index is crucial for faster data
●
retrieval. With the set_index method, we can select
any column as the index.
Slicing: DataFrames can be sliced using the .loc
●
and .iloc methods. While .loc operates on labels, .iloc
operates on integer-based indexing.
Handling Missing Data
●
Often, datasets will have missing or NaN values, and
●
handling these appropriately is crucial.
dropna(): This method removes any rows or columns
●
with missing data.
fillna(): Replaces missing values with a specified value
●
or method (e.g., forward fill, backward fill).
isna() and notna(): These methods help identify which
●
values are missing or not missing, respectively.
Grouping and Aggregating Data
●
groupby(): This method is a powerful tool that groups
●
data based on certain criteria, facilitating subsequent
aggregation.
Aggregation: Once data is grouped, we can apply
●
several aggregation functions such as sum(), mean(),
median(), count(), etc., on these groups. This aids in
summarising large datasets.
pivot_table(): This function creates a spreadsheet-style
●
pivot table, enabling multi-dimensional analysis.
Merging, Joining, and Concatenating DataFrames
●
Concatenate: Using the concat() function, we can stack
●
multiple DataFrames along rows or columns.
Merge: Similar to SQL-style joins, the merge() function
●
lets us combine DataFrames based on common
columns.
Join: With the join() method, we can combine
●
DataFrames based on their indices or on a key column.
4.8 Advanced Pandas Features
4.8.1 Pivot Tables and Cross-tabulation
Pivot Tables: Pivot tables are a handy tool when it comes to
●
data summarization. They help in reshaping data by rotating
the dataset to produce a summarised table.
Key Components:
●
Values: The columns you wish to aggregate.
●
Index: The columns to be used as rows of the
●
pivot table.
Columns: The columns to be used as the columns
●
of the pivot table.
Aggfunc: The aggregation function to be used,
●
e.g., 'sum', 'mean'.
df.pivot_table(values='D', index=['A', 'B'], columns=['C'],
aggfunc=np.sum)
Cross-tabulation: This is a method to quantitatively analyse
●
the relationship between multiple categorical variables. It's a
type of contingency table in statistics.
pd.crosstab(df['column1'], df['column2'])
4.8.2 Date and Time Series Handling
Time series data is ubiquitous and has unique characteristics that
necessitate specialised handling:
Timestamps: Represents specific points in time. Pandas
●
provides the Timestamp type.
pd.Timestamp('2023-08-23 10:05:00')
Periods: Represents time spans, like days, months, quarters,
●
etc.
pd.Period('2023-08', 'M')
Time Offsets: Represents a duration or difference between
●
time spans.
pd.Timedelta(days=5)
Date Range: Used to generate a range of dates.
●
pd.date_range('2023-08-01', periods=5, freq='D')
4.8.3 Categorical Data Handling
Data often comes in categories, and efficient handling of such
data types can speed up operations:
Category Type: Pandas has a category datatype for
●
categorical data. This can save memory and also set a logical
order.
df['column'] = df['column'].astype('category')
Ordered Categories: Categories can be ordered to respect
●
logical ordering, e.g., Low < Medium < High.
category_order = ['Low', 'Medium', 'High']
df['ordered_category'] =
df['column'].astype(CategoricalDtype(category_order,
ordered=True))
4.8.4 Text Data Manipulation
Pandas provides string methods that can be applied per element,
facilitating efficient text data manipulation:
String Methods: Almost all Python's built-in string methods
●
are mirrored in Pandas and can be accessed with the .str
accessor.
df['column'].str.upper() # Converts text to uppercase
Regular Expressions: Pandas integrates well with regular
●
expressions, allowing pattern matching and more.
df['column'].str.extract(r'(\d{4})') # Extracts a 4-digit number
4.8.5 Visualisation Using Pandas
Data visualisation is a pivotal part of data analysis:
Quick Plots: Pandas interfaces with the Matplotlib library to
●
offer quick, in-line data visualisation.
df.plot(kind='line', x='date_column', y='value_column')
Histograms, Bar Plots, and More: Without the need for
●
extensive customization, you can generate histograms, bar
plots, scatter plots, and more directly from a Pandas
DataFrame.
df['value_column'].hist()
4.9 Real-World Applications with Pandas
Pandas, a high-level data manipulation library in Python, offers
powerful tools to efficiently handle and analyse structured data.
Beyond its basic functionality, Pandas can be applied to a
multitude of real-world scenarios, providing solutions in data
cleaning, time series analysis, data exploration, and visualisation.
4.9.1 Case Study: Data Cleaning and Preparation
Data cleaning and preparation is an essential step in the data
analysis process, accounting for a significant portion of the
workload of data scientists and analysts. Real-world data often
contains inconsistencies, missing values, outliers, and other
anomalies that could skew analysis and results.
Handling Missing Data: Using methods like fillna(), dropna(),
●
and interpolation to address gaps in datasets.
Data Transformation: Tools such as replace(), map(), and
●
apply() to transform data points, convert data types, or
apply functions to a series or DataFrame.
Duplicate Removal: Methods like duplicated() and
●
drop_duplicates() ensure that the dataset is free from
redundant entries.
Outlier Detection and Treatment: Leveraging statistical
●
methods to detect unusual values and take corrective
actions.
Standardising Data: Ensuring that data is in a consistent
●
format or scale, for example using normalisation.
4.9.2 Case Study: Time Series Analysis
Time series data is a sequence of data points indexed in time
order. In finance, economics, and other fields, time series analysis
is a crucial tool. Pandas provides a robust framework for working
with time series data.
Datetime Indexing: Create a time-based index using
●
pd.to_datetime(), enabling easier time-based operations.
Resampling: Change the frequency of the data with
●
methods like resample() and asfreq(), which can be used to
downsample or resample time series data.
Time Zone Handling: Handle time data across various time
●
zones with methods like tz_localize() and tz_convert().
Shifting and Lagging: Shift data points in time using shift()
●
method for operations like calculating differences over time.
Rolling Window: Compute statistics over a rolling window,
●
useful for moving averages and other rolling metrics.
4.9.3 Case Study: Data Exploration and Visualization
Understanding your data is crucial before diving into deeper
analysis or modelling. Pandas, often in combination with
visualisation libraries like Matplotlib or Seaborn, provides a suite
of tools for this purpose.
Descriptive Statistics: Using methods like describe(), mean(),
●
median(), and std() to get a summary of datasets.
Correlation and Covariance: Assess relationships between
●
variables using corr() and cov().
Unique Values, Counts, and Membership: Identify and
●
count unique values using unique() and value_counts().
Histograms and Box Plots: Visualise data distributions. With
●
integration to libraries like Matplotlib, one can easily
generate histograms, box plots, and other charts.
Scatter Plots and Hexbin Plots: Visualise bivariate
●
relationships and densities in datasets.
4.10 Summary
❖NumPy, short for "Numerical Python," is a foundational
package for scientific computing in Python. It provides a
multi-dimensional array object and tools for performing fast
mathematical operations on these arrays.
❖Pandas is a high-level data manipulation tool developed on
top of the Python programming language. It introduces two
primary data structures, Series (1-dimensional) and
DataFrame (2-dimensional), designed for data analysis.
❖Arrays in NumPy are homogeneous, multi-dimensional
tables of numbers, allowing efficient operations. They are
superior in performance compared to traditional Python lists,
especially for numerical operations.
❖DataFrames are the primary object in Pandas. They
represent tabular data with rows and columns, similar to a
spreadsheet. DataFrames allow for complex operations like
grouping, merging, and reshaping.
❖Both NumPy and Pandas offer extensive functionalities for
data manipulation. While NumPy is more focused on
numerical operations, Pandas provides tools for cleaning,
transforming, and analysing structured data.
❖In the realm of Data Science, NumPy and Pandas serve as
the backbone for data analysis in Python. Their efficient and
versatile operations make it easier for data scientists and
analysts to extract insights from data.
4.11 Keywords
Array: In NumPy, an array refers to a grid of values, all of
●
the same type, indexed by a tuple of non-negative integers.
Arrays in NumPy can be multi-dimensional. The number of
dimensions is the rank of the array, and the shape of an
array is a tuple of integers giving the size of the array along
each dimension.
DataFrame : A DataFrame is a two-dimensional, size-
●
mutable, heterogeneous tabular data structure with
labelled axes (rows and columns) in Pandas. It can be
thought of as a spreadsheet or an SQL table. DataFrames
make it easy to manipulate, analyse, and visualise
structured data in Python.
Broadcasting: Broadcasting refers to the way NumPy
●
handles element-wise binary operations with arrays of
different shapes. It provides a means to perform these
operations without creating redundant copies of data,
leading to efficient algorithm implementations.
Series : A Series is a one-dimensional labelled array-like
●
structure in Pandas. It can hold any data type, including
integers, floats, strings, and Python objects. Series is similar
to a column in a spreadsheet or an array in NumPy, but with
labelled indices.
Linear Algebra : NumPy provides a suite of functions to
●
perform linear algebra operations. These functions can help
in solving systems of linear equations, computing
determinants, eigenvalues, and eigenvectors, and other
matrix-related operations crucial for data science tasks.
Grouping : Grouping refers to a process involving one or
●
more of the following steps in Pandas:
Splitting the data based on some criteria.
●
Applying a function to each group independently.
●
Combining the results into a data structure. The
●
groupby function is used for this purpose, allowing for
complex data aggregation tasks.
4.12 Self-Assessment Questions
1. How can you differentiate between a Pandas DataFrame and
a Series?
2. What is the primary function of the reshape method in
NumPy?
3. Which method in Pandas is most suitable for handling
missing data in a DataFrame?
4. What is the purpose of the groupby function in Pandas, and
how does it differ from the pivot_table method?
5. How do you perform element-wise multiplication between
two NumPy arrays of the same shape?
4.13 Case Study
Title: Optimising Inventory Management using Python
Background: Smith & Co., a popular retail store in New Delhi, had
been facing challenges in managing its inventory efficiently. The
main problems included overstocking of certain items leading to
wastage, while understocking of other items resulted in missed
sales opportunities. They primarily relied on manual methods and
intuition for inventory management.
In an effort to optimise this process, Smith & Co. hired Meera, a
recent BCA graduate with expertise in Python programming.
Meera decided to use Python's data analytics capabilities to make
data-driven inventory decisions.
Approach: Meera began by collecting historical sales data and
inventory levels of the past two years. She used the pandas library
in Python to clean, process, and analyse the data. After data
cleansing, she started with a simple exploratory data analysis to
understand sales trends, seasonal variations, and products with
high demand variability.
With insights from the data, Meera then employed the
statsmodels library to forecast future sales for each product.
Based on the predicted sales and the desired service levels, she
calculated the optimal inventory levels for each product using a
simple economic order quantity (EOQ) model.
Outcome: After three months of implementing Meera's data-
driven inventory system, Smith & Co. observed a 20% reduction in
inventory holding costs and a 15% increase in sales due to fewer
stockouts. The system also identified certain products that were
consistently underperforming, allowing the store to make
informed decisions about discontinuing those items or promoting
them differently.
By leveraging Python's programming and data analysis capabilities,
Meera transformed Smith & Co.'s inventory management system,
turning challenges into profitable solutions.
Questions:
1. How did Meera use the pandas library in the case study?
2. What methodology did Meera apply to forecast future sales
for each product?
3. What impact did the new inventory system have on Smith &
Co.'s sales and holding costs?
4.14 References
1. "Python for Data Analysis" by Wes McKinney
2. "Python Data Science Handbook" by Jake VanderPlas
3. "NumPy Beginner's Guide" by Ivan Idris
4. "Pandas for Everyone: Python Data Analysis" by Daniel Y.
Chen
5. "Mastering Pandas" by Femi Anthony


---

# M5: Data Visualization

## Key Topics
- Matplotlib
- Seaborn
- Scatter Plot
- Box Plot
- Histogram
- Subplots
- Plotting
- Visualization
- Charts

## Complete Content

Course: MScDS
Python Programming
Module: 5
Learning Objectives:
1. Understand the Importance of Data Visualization
2. Master Basic to Advanced Matplotlib Functionality
3. Interpret Common Data Visualisations
4. Integrate Multiple Plots
5. Explore Advanced Visualisations with Seaborn
6. Apply Data Visualization Techniques in Real-world
Scenarios
Structure:
5.1 Introduction to Data Visualisation
5.2 Getting Started with Matplotlib
5.3 Scatter Plots with Matplotlib
5.4 Box Plots and Their Use Cases
5.5 Working with Multiple Plots: Subplots in Matplotlib
5.6 Data Visualization Case Studies
5.7 Introduction to Seaborn: Advanced Data Visualization
5.8 Summary
5.9 Keywords
5.10 Self-Assessment Questions
5.11 Case Study
5.12 Reference
5.1 Introduction to Data Visualization
In the contemporary digital era, data has emerged as an invaluable
asset. With the proliferation of data in almost every sphere of
activity, understanding this vast amount of information has
become a challenge. This is where Data Visualization comes into
play. Data Visualization, in the context of Python programming and
beyond, refers to the graphical representation of information and
data. Using visual elements like charts, graphs, and maps, data
visualisation tools provide an accessible way to understand trends,
outliers, and patterns in data.
5.1.1 Why is Data Visualisation Important?
Better Interpretation and Understanding: Visualisation
●
translates complex datasets into a form that is easy to
understand, allowing both technical and non-technical
individuals to derive insights. For instance, a spreadsheet
with thousands of rows might be difficult to interpret, but a
pie chart or a bar graph can instantly convey the distribution
and trends.
Faster Decision Making: In the fast-paced world, swift
●
decision-making is crucial. A visual representation can often
allow decision-makers to see patterns much more quickly
than trawling through raw data.
Identification of Patterns, Correlations, and Trends:
●
Visualizing data makes it easier to identify underlying
patterns, correlations between different variables, and
emerging trends. For example, a line graph can show how
sales have changed over time, revealing periods of growth or
decline.
Enhanced Memory Retention: Humans are primarily visual
●
creatures. We tend to remember visual information better
than written or spoken information. Hence, data visualisation
aids in better memory retention.
Effective Storytelling: Visual data has the power to tell a
●
story. When pitching an idea or explaining a concept, visuals
can often be more persuasive than raw numbers.
5.1.2 Key Principles of Effective Data Visualization
For data visualisation to be effective, especially when using
Python's vast array of tools and libraries, certain principles should
be kept in mind:
1. Simplicity is Key: Overloading a visual with too much
information can make it confusing. The main aim should be
to convey the message as clearly and simply as possible.
2. Use Appropriate Visualisation: The type of data determines
the type of visualisation. For instance, for temporal patterns,
line graphs are ideal, while for part-to-whole relationships,
pie charts can be used.
3. Maintain Consistency: Consistency in colours, fonts, and
styles ensures clarity and avoids confusion. For example, if
one graph uses blue to represent males and pink for females,
it should remain consistent throughout all visualisations.
4. Interactive Elements: Especially in digital formats,
interactivity (like zooming, filtering, and drilling down) can
enhance the user's experience and provide deeper insights.
5. Accuracy and Integrity: The visualisation must represent
data truthfully. Any misrepresentation, intentional or not,
can lead to wrong conclusions and decisions.
6. Consider the Audience: Understand the level of expertise
and knowledge of the audience. A visual meant for a team of
data scientists can be more complex than one meant for the
general public.
5.2 Getting Started with Matplotlib
Matplotlib is an illustrious library in the Python programming
ecosystem. It is employed predominantly for visualising data in a
manner that's insightful and cogent. Born out of the need for a
high-quality plotting utility for Python, Matplotlib has grown to be
an indispensable tool for students, researchers, and data analysts.
Its functionalities are not limited to just producing static, animated,
or interactive visualisations, but it also provides an extensive array
of functions and modules to customise and hone these
visualisations to perfection.
Key Features:
Versatility: Capable of producing line plots, scatter plots, bar
●
plots, error bars, histograms, power spectra, pie charts, and
much more.
Integration: Works harmoniously with many operating
●
systems and graphic backends.
Customizability: Allows intricate control over every element
●
in a plot, catering to even niche requirements.
5.2.1 Basic Plotting with Matplotlib
Getting started with Matplotlib is straightforward, especially when
using its sub-library pyplot. Let's consider a rudimentary example
of plotting a line graph:
import matplotlib.pyplot as plt # Sample data x = [1, 2, 3, 4, 5] y =
[1, 4, 9, 16, 25] # Plotting the data plt.plot(x, y) # Display the plot
plt.show()
In the above code:
We first import the necessary library.
●
Sample data x and y are then defined.
●
Using plt.plot(), we plot the data.
●
Finally, plt.show() displays the plot to the user.
●
5.2.2 Customising Plots: Titles, Labels, and Legends
To produce plots that are both intuitive and professional,
customization is pivotal. Here's how you can refine your plots:
Titles: Use plt.title("Your Title Here") to give your plot a
●
descriptive title.
Labels: To label the x and y axes, use plt.xlabel("X-axis
●
Label") and plt.ylabel("Y-axis Label") respectively.
Legends: Especially useful when dealing with multiple plots
●
in a single figure. Legends help differentiate between these
plots. After labelling your plots (using the label argument
inside plt.plot()), invoke plt.legend() to display the legend.
Here's a brief illustration:
import matplotlib.pyplot as plt x = [1, 2, 3, 4, 5] y1 = [1, 4, 9, 16, 25]
y2 = [1, 8, 27, 64, 125] # Plotting the data with labels plt.plot(x, y1,
label='y = x^2') plt.plot(x, y2, label='y = x^3') # Adding title and
labels plt.title("Sample Polynomial Plots") plt.xlabel("X-axis")
plt.ylabel("Y-axis") # Displaying the legend plt.legend() # Showing
the plot plt.show()
5.3 Scatter Plots with Matplotlib
A scatter plot is a type of data visualisation that uses dots to
represent the values obtained for two different variables - one
plotted along the x-axis and the other plotted along the y-axis. It's
particularly useful when you want to observe relationships or
patterns between these two variables. For instance, scatter plots
are often used to depict the correlation between variables in fields
like economics, biology, and physics. A linear trend in the points
might suggest a direct correlation between the variables, while a
more scattered distribution might indicate a lack of correlation or
a more complex relationship.
5.3.1 Creating Basic Scatter Plots
To create a scatter plot in Python, the popular data visualisation
library Matplotlib can be employed. Here's a basic step-by-step
guide:
1. Setting Up Your Environment:
Begin by installing Matplotlib if you haven't already
●
using pip:
pip install matplotlib
Then, import the necessary modules in your Python
●
script:
import matplotlib.pyplot as plt
2. Basic Scatter Plot Creation:
With your data ready, create a simple scatter plot using the
following code:
x = [1, 2, 3, 4, 5] # Example data for x-axis y = [2, 3.5, 1, 4, 6] #
Example data for y-axis plt.scatter(x, y) plt.xlabel('X Values')
plt.ylabel('Y Values') plt.title('Basic Scatter Plot') plt.show()
3. This will display a basic scatter plot of the x and y data.
5.3.2 Customising Scatter Plots: Colour, Size, and Style
Scatter plots can be customised in multiple ways to better
represent data or to highlight specific aspects of the data:
1. Colour:
The colour of the dots can be changed using the c
●
parameter:
plt.scatter(x, y, c='red') # This will change the dots to red
2. Size:
The size of the dots can be altered using the s
●
parameter. This can either be a single value (to set all
dot sizes uniformly) or a list of values (to set the sizes
individually):
plt.scatter(x, y, s=50) # Uniform size for all dots sizes = [10, 50, 100,
200, 250] # Individual sizes for each dot plt.scatter(x, y, s=sizes)
3. Style:
The style or shape of the dots can be changed using the
●
marker parameter:
plt.scatter(x, y, marker='^') # This will change the dots to triangles
4. Additional Styling:
Edge colours, line widths, and more can be added for
●
further customization:
plt.scatter(x, y, c='green', edgecolors='black', linewidths=0.5,
alpha=0.7)
5. This creates green dots with black edges, a certain line width,
and a transparency (alpha) level of 0.7.
5.4 Box Plots and Their Use Cases
A box plot, also known as a whisker plot, is a standardised way of
displaying the distribution of data based on a five-number
summary: minimum, first quartile (Q1), median, third quartile (Q3),
and maximum. It provides a bird’s-eye view of the distribution of
the data, its variability, and outliers.
Use Cases:
Comparing distributions among multiple groups or datasets.
●
Identifying potential outliers in the dataset.
●
Visualising spread and skewness of the dataset.
●
Summarising large datasets compactly.
●
5.4.1 Understanding the Anatomy of a Box Plot
Box: Represents the interquartile range (IQR) between the
●
first and third quartiles. The height of the box is indicative of
the range within which the central 50% of values fall.
Median (Second Quartile, Q2): It's the line inside the box,
●
dividing data into two equal parts. Half of the data falls
below the median and half above.
Whiskers: These extend from the edges of the box to the
●
minimum and maximum values, excluding potential outliers.
Outliers: Typically represented by dots or other symbols
●
outside the whiskers. A common method to determine
outliers is any value that is more than 1.5 times the IQR
above the third quartile or below the first quartile.
5.4.2 How to Create Box Plots in Matplotlib
Matplotlib is a comprehensive plotting library in Python. Here's a
simple way to create a box plot using Matplotlib:
import matplotlib.pyplot as plt # Sample data data = [20, 21, 23, 24,
24.5, 25, 27, 28, 30, 31, 33, 35, 36, 40, 45] plt.boxplot(data)
plt.title("Sample Box Plot") plt.show()
This code will display a box plot of the sample data. To create
multiple box plots side-by-side, pass a list of lists or a 2D array to
boxplot().
5.4.3 Interpreting Box Plots: Outliers, Medians, and Quartiles
Median (Q2): As mentioned, it divides the dataset into two
●
halves. If the median is closer to Q1 than Q3, it indicates
skewness towards lower values and vice versa.
Quartiles (Q1 & Q3): Q1 is the median of the first half, and
●
Q3 is the median of the second half of the data. The distance
between Q1 and Q3 (IQR) provides insights into the data
spread.
Outliers: Data points that lie beyond the whiskers. Outliers
●
can be potential errors, but they could also be significant
real-world observations. It’s essential to investigate the
nature of outliers rather than directly discarding them.
Whiskers: They provide insights into the spread of the
●
majority of the data. If whiskers are long, the data is spread
out; if short, the data is concentrated around the median.
5.5 Working with Multiple Plots: Subplots in Matplotlib
In data visualisation, it's often necessary to present multiple plots
side by side for comparative analysis or to illustrate different
facets of data. This is where subplots come into play. A subplot, in
the Matplotlib, refers to a single plot within a collection of plots
presented in an organised grid within a single figure. This capability
empowers data scientists, researchers, and students alike to
convey intricate data stories in a structured manner.
5.5.1 Creating Multiple Plots in a Single Figure
To create multiple plots in a single figure using Matplotlib, you'll
primarily use the subplot() function. Here's how you can do it:
Basic Syntax:
●
subplot(nrows, ncols, index) where:
●
nrows – Number of rows in the subplot grid.
●
ncols – Number of columns in the subplot grid.
●
index – Index of the subplot you want to create,
●
starting from 1 and moving left to right and then
top to bottom.
Example:
●
import matplotlib.pyplot as plt # Create a new figure fig =
plt.figure() # Create a subplot in the first grid position ax1 =
fig.add_subplot(2, 2, 1) ax1.plot([1, 2, 3], [4, 5, 6]) # Create a
subplot in the second grid position ax2 = fig.add_subplot(2, 2,
2) ax2.plot([1, 2, 3], [6, 5, 4]) plt.show()
In this example, we've created a 2x2 grid and populated the
first two positions with simple line plots.
5.5.2 Adjusting Subplot Spacing and Positioning
When working with multiple subplots, it's often essential to adjust
the spacing between plots to ensure that everything looks
organised and that axis labels/titles don't overlap.
tight_layout():
●
This function automatically adjusts the spacing
●
between subplots to minimise overlap.
plt.tight_layout()
subplots_adjust():
●
This function gives finer control over the spacing
●
between subplots. You can adjust the left, right, bottom,
top, wspace (width space), and hspace (height space)
parameters.
plt.subplots_adjust(left=0.1, right=0.9, bottom=0.1, top=0.9,
wspace=0.5, hspace=0.5)
5.6 Data Visualization Case Studies
5.6.1 Case Study 1: Analysing Trends in Time Series Data
Introduction: Time series data refers to data points indexed or
listed in a chronological order. A good visualisation can help to
identify patterns, anomalies, or trends in the data over time.
Python Libraries: Primarily, pandas for data manipulation and
matplotlib or seaborn for visualisation.
Steps and Considerations:
1. Loading Data: Start by loading the data into a pandas
DataFrame. Typically, data for time series analysis comes in
CSV or Excel formats.
2. Data Cleaning: Ensure that the dates are in a consistent
format and sort data chronologically.
3. Plotting: Use line plots for most time series data as they
highlight the sequential nature.
Tip: For seasonal data, consider breaking the data down
●
into its components using decomposition methods.
4. Highlight Anomalies: If there are any spikes or drops,
annotate them to provide context.
5. Smoothing: For noisy data, use rolling averages to make the
trends more apparent.
Example: Tracking monthly sales data for a retail store in India to
determine peak shopping months.
5.6.2 Case Study 2: Comparing Distributions Across Categories
Introduction: This involves visually comparing how data is spread
across different categories or groups, which helps in identifying
patterns or differences between these groups.
Python Libraries: Again, pandas for data handling and matplotlib
or seaborn for visualisation.
Steps and Considerations:
1. Loading Data: Start by reading the data into a pandas
DataFrame.
2. Choosing Right Plot: Depending on the data:
Box Plots: Show the quartiles of the dataset and
●
identify outliers.
Violin Plots: Combine aspects of box plots and density
●
plots, providing a deeper understanding of the
distribution.
Histograms: Useful for visualising the distribution of a
●
dataset.
3. Multiple Categories: For comparing multiple categories, side-
by-side box plots or stacked histograms can be useful.
4. Colour Coding: Use distinct colours for different categories to
differentiate and make the visualisation clearer.
Example: Comparing test scores of students from different states
in India to see if there's a significant difference in distributions.
5.6.3 Case Study 3: Visual Exploration of Multi-dimensional Data
Introduction: Multi-dimensional data involves more than two
variables. Visualising such data can be complex but is vital to gain
insights from multiple aspects of data simultaneously.
Python Libraries: pandas for data wrangling, matplotlib and
seaborn for basic plots, and plotly or bokeh for interactive
visualisations.
Steps and Considerations:
1. Loading Data: Initialise by loading data into a DataFrame.
2. Choosing Right Plot: Depending on the dimensions:
Scatter Plots with Colour Coding: X and Y axes can
●
represent two variables, and points can be colour-
coded based on a third variable.
3D Plots: Useful but can be harder to interpret. Ensure
●
interactivity for better exploration.
Pair Plots: They plot pairwise relationships in a dataset.
●
By using pair plots, we can immediately see the
distributions of single variables and relationships
between two variables.
Parallel Coordinates: Plotting each feature on a
●
separate column and then drawing lines connecting the
features for each data sample.
3. Interactivity: Especially for multi-dimensional data,
interactive plots that allow zooming, panning, and tooltips
can be highly beneficial.
4. Dimensionality Reduction: Techniques like PCA (Principal
Component Analysis) can be used to reduce the dimensions
of the data and visualise it in a 2D or 3D space.
Example: Analysing a dataset of smartphone specifications and
sales in India, which includes variables like screen size, battery life,
price, and annual sales.
5.7 Introduction to Seaborn: Advanced Data Visualization
5.7.1 Why Choose Seaborn Over Matplotlib?
While both Matplotlib and Seaborn are incredibly powerful
libraries for data visualisation in Python, there are a few distinct
reasons why one might opt for Seaborn:
Simplicity & Aesthetics: Seaborn comes with several
●
attractive themes and styles by default, which often require
much less code than customising Matplotlib plots. The
resultant plots are not only visually appealing but also convey
information more efficiently.
Integrated Data Structures: Seaborn integrates seamlessly
●
with the data structures from Pandas, a popular data
manipulation library in Python. This integration means you
can directly use Pandas data frames, making the visualisation
process more fluid.
Enhanced Functionality: Seaborn provides a higher-level
●
interface and additional plot types, particularly useful for
statistical visualisations. Where Matplotlib leaves off,
Seaborn picks up and extends the capabilities.
Statistical Layers: Seaborn's main advantage is its ability to
●
visualise statistical relationships easily. These functionalities
are embedded natively into its plotting functions, ensuring
that users can glean insights without having to manually
compute statistical measures.
5.7.2 Seaborn's Data-centric Approach to Visualization
The data-centric approach of Seaborn stands out as a core feature
that distinguishes it from other libraries. What does this mean?
Focus on Datasets: Seaborn's API is specifically designed to
●
work with Pandas DataFrames, allowing for a more intuitive
understanding and handling of data. The variables in the
DataFrame can be directly referenced when creating plots.
Automatic Estimation: When plotting statistical relationships,
●
Seaborn can automatically compute and visualise certain
estimates (like a regression line) without requiring the user
to do it manually.
Facet Plots: Seaborn's FacetGrid allows users to map plots to
●
subsets of data easily. This feature makes it incredibly
efficient to visualise high-dimensional data by separating it
into multiple panels on a single figure.
5.7.3 Popular Seaborn Plots: Violin Plot, Pair Plot, and Heatmap
Seaborn offers a plethora of plotting choices, and among these,
three of the most widely used are:
Violin Plot:
●
Merges the aspects of a box plot and kernel density
●
plot.
Provides a visualisation of the distribution of the data,
●
its probability density, and its cumulative distribution.
Especially useful when you want to understand the
●
distribution of a variable across different categories.
Pair Plot:
●
Facilitates visualisation of multidimensional data.
●
Displays pairwise relationships between several
●
variables in a dataset.
It's particularly useful for a quick examination of the
●
relationships among numerical variables.
Heatmap:
●
Represents data in a 2-dimensional grid, where values
●
are represented as colours.
Perfect for visualising correlation matrices or any other
●
form of matrix data where the colour intensity can
represent a value.
5.8 Summary
❖The graphical representation of information and data. By
using visual elements like charts, graphs, and maps, data
visualisation tools provide an accessible way to see and
understand trends, outliers, and patterns in data.
❖A comprehensive library for creating static, animated, and
interactive visualisations in Python. It offers a variety of plots
and charts to display data in a visual context.
❖Scatter Plots is a type of data visualisation that uses dots to
represent the values obtained for two different variables -
one plotted along the x-axis and the other plotted along the
y-axis. It's used to observe relationships between variables.
❖Box Plots is also known as a whisker plot, this visualisation
displays a summary of a set of data values. It shows
properties like the minimum, first quartile, median, third
quartile, and maximum and can be used to detect outliers in
the data.
❖A tool in Matplotlib that allows the creation of multiple plots
in a single figure. Each subplot is an individual plot, and they
can be organised in a grid format.
❖An advanced data visualisation library based on Matplotlib. It
provides a higher-level interface for creating attractive and
informative statistical graphics. It's especially useful for
visualising complex datasets.
5.9 Keywords
Matplotlib: Matplotlib is a plotting library for the Python
●
programming language and its numerical mathematics
extension, NumPy. It provides an object-oriented API for
embedding plots into applications that use general-purpose
GUI toolkits like Tkinter, wxPython, Qt, or GTK. Matplotlib is
often used for creating static, interactive, and animated
visualisations in Python.
Scatter Plot: A scatter plot (or scatter graph) is a type of data
●
visualisation that uses dots to represent the values obtained
for two different variables – one plotted along the x-axis and
the other plotted along the y-axis. It's used to observe
relationships between the two variables.
Box Plot (or Box-and-Whisker Plot): A box plot is a
●
standardised way of displaying the distribution of data based
on a five-number summary: the minimum, the maximum, the
sample median, and the first and third quartiles. It provides a
visual summary that enables the comparison of distributions
between different datasets.
Subplots: Subplots refer to multiple plots in a single figure.
●
They are used to display multiple visualisations side-by-side,
for comparison or to observe trends and patterns across
different datasets or views of the same data.
Case Study: A case study in data visualisation typically refers
●
to an in-depth exploration of specific datasets, often with the
intent of uncovering insights, patterns, or relationships.
Through these case studies, theoretical knowledge is applied
to real-world or simulated data to demonstrate the utility
and power of visualisation techniques.
Seaborn: Seaborn is a data visualisation library based on
●
Matplotlib. It provides a higher-level, more aesthetically
pleasing interface for creating stylish statistical graphics.
Seaborn comes with several built-in themes and colour
palettes to make visualisations attractive and informative.
5.10 Self-Assessment Questions
1. How would you differentiate between the libraries
Matplotlib and Seaborn in terms of their usage for data
visualisation in Python?
2. What is the primary purpose of a box plot and what key
components can you identify within it?
3. Which method in Matplotlib would you use to create
multiple plots within a single figure?
4. How can you customise the appearance of a scatter plot in
Matplotlib, particularly in terms of point colour and size?
5. What advantages does Seaborn offer when it comes to
visualising multidimensional data compared to Matplotlib?
5.11 Case Study
Title: Streamlining Customer Feedback with Python at
'BooksUnlimited'
Introduction:
'BooksUnlimited' is a thriving mid-sized bookstore located in
downtown New Delhi. With the increasing competition from
digital platforms, they felt the need to elevate their in-store
experience and sought feedback from their customers. They
distributed feedback forms, and within a month, they collected
over a thousand written responses.
The challenge? Analysing this extensive data manually would be a
herculean task. The management, familiar with Python's
capabilities, decided to employ it to automate the process.
Background:
They tasked a small team, which included a Python developer, to
build a script to analyse the feedback. The primary goal was to
categorise the feedback into different buckets like 'Product
Availability', 'Ambience', 'Staff Behavior', 'Pricing', and 'Others'.
The team used Python's NLTK library for Natural Language
Processing. The feedback was first tokenized (breaking text into
words) and cleaned of stop words (common words like 'and', 'the').
They then employed a technique called 'Word Frequency Analysis'
to identify the most recurring themes.
The results were astonishing. Over 65% of the feedback touched
upon 'Product Availability', making it clear where the company's
primary focus should be. Many customers wanted more diverse
genres and regional literature. The ambience of the bookstore was
well-appreciated, with mentions of its cosy reading nooks and the
quiet atmosphere.
Based on this analysis, 'BooksUnlimited' expanded its inventory,
especially in the regional literature section. The results? A 20%
increase in footfall and a significant surge in sales over the next
quarter.
Python not only streamlined the process but also provided
actionable insights that drove business growth.
Questions:
1. What primary method did the team at 'BooksUnlimited' use
to categorise the feedback from customers?
2. Which category received the most feedback, and what action
did 'BooksUnlimited' take based on this insight?
3. How did Python contribute to the business growth of
'BooksUnlimited'?
5.12 References
1. "Python Plotting with Matplotlib and Seaborn" by Ben Root
and Michael Droettboom
2. "Python Data Science Handbook" by Jake VanderPlas
3. "Storytelling with Data: A Data Visualization Guide for
Business Professionals" by Cole Nussbaumer Knaflic
4. "Data Visualization with Python and JavaScript" by Kyran
Dale
5. "Interactive Data Visualization for the Web" by Scott Murray


---

