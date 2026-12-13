# Table of Contents

- [Variables and Basic Types](#variables-and-basic-types)
- [Operators](#operators)
- [Practical Examples](#practical-examples)
- [Resources](#resources)

# Variables and Basic Types

## Variables

- Variables are used to store data that can be referenced and manipulated during program execution
- Essentially a name that is assigned to a value
- Does not require explicit type declaration in Python (not "statically typed"), type is inferred based on the assigned value
- Every variable in Python is an object (Python is completely object oriented)

### Rules for Naming Variables

- Can contain letters, digits and underscores (\_)
- First character cannot be a digit
- Case-sensitive
- Keywords (if, else, for etc.) cannot be used

### Value Assignment

_1. Basic Assignment_

```python
x = 5
y = 3.14
z = "Hi"
```

_2. Dynamic Typing_

```python
x = 10
x = "Now a string"
```

_3. Assigning Same Value_

```python
a = b = c = 100
print(a, b, c)  # 100 100 100
```

_4. Assigning Different Values_

```python
x, y, z = 1, 2.5, "Python"
print(x, y, z)  # 1 2.5 Python
```

### Object Reference

When `x = 5` is executed, Python creates an object to represent the value 5 and makes x reference it -

```mermaid
flowchart LR
  x[X]
  five[5]
  x --> five
```

Let's assign another variable `y` to the variable `x`, like `y = x` -

```mermaid
flowchart LR
  x[X]
  five[5]
  y[Y]
  x --> five
  y --> five
```

> This statement creates `y` and references the same object as `x`, not `x` itself. This is called a **Shared Reference**.

Now, if we write `x = 'Alice'` -

```mermaid
flowchart LR
  x[X]
  five[5]
  y[Y]
  alice[Alice]
  x --> alice
  y --> five
```

Variable `y` remains unchanged, still referencing the original object `5`.

Now, if we assign `y = "Computer"`, then -

```mermaid
flowchart LR
  five[5]
  x[X]
  y[Y]
  alice[Alice]
  computer[Computer]
  garbage[Garbage]
  x --> alice
  y --> computer
  five --> garbage
```

The object `5` is not being referenced anymore, and hence eligible for garbage collection.

### Variable Reassignment

```python
x = 1
y = x
y = y + 1

print(x) # 1
print(y) # 2
```

- Initially, both `x` and `y` reference object `1`
- After `y = y + 1`, `y` references a new object `2` while `x` still references `1`. So, **changing `y` does not affect `x`**

### Deleting a Variable

- `del` keyword is used to delete a variable from memory
- After deletion, the variable can no longer be accessed

```python
x = 10
del x
print(x) # ERROR! NameError: name 'x' is not defined
```

## Basic Types

```mermaid
flowchart TD
    PythonDataTypes[Python Data Types]
    Numeric[Numeric]
    Dictionary[Dictionary]
    Boolean[Boolean]
    Set[Set]
    SequenceType[Sequence Type]
    PythonDataTypes --> Numeric
    PythonDataTypes --> Dictionary
    PythonDataTypes --> Boolean
    PythonDataTypes --> Set
    PythonDataTypes --> SequenceType

    Integer[Integer]
    Float[Float]
    ComplexNumber[Complex Number]
    Numeric --> Integer
    Numeric --> Float
    Numeric --> ComplexNumber

    String[String]
    List[List]
    Tuple[Tuple]
    SequenceType --> String
    SequenceType --> List
    SequenceType --> Tuple
```

### Numeric Data Types

- Store numeric values
- Can be an integer, floating number or even a complex number
- Python supports three main numeric types:
  - **Integers:** represented by `int` class, can contain positive or negative whole numbers (without fractions or decimals)
  - **Float:** represented by `float` class, real number with a floating-point representation, specified by a decimal point
  - **Complex:** represented by `complex` class, stores numbers with real and imaginary parts - `2+3j`

Examples:

```python
a = 5
b = 5.0
c = 2 + 4j

print(type(a))  # <class 'int'>
print(type(b))  # <class 'float'>
print(type(c))  # <class 'complex'>
```

### Sequence Data Types

- Ordered collection of items
- Can be of similar or different data types
- Elements in a sequence can be accessed using indexes

_1. String_

- Used to store text data
- Represented using the `str` class
- Can be created using single, double or triple quotes

Examples:

```python
s = 'Welcome to the Alien World'
print(s)  # Welcome to the Alien World
print(type(s))  # <class 'str'>

# access with index (0 based from start, 1 based from end)
print(s[1])  # e
print(s[-1]) # d (from the end)
```

_2. List_

- Ordered and **mutable** collection
- Store multiple items in a single variable
- Elements in a list can be of different data types and are accessed using indexes

```python
a = [1, 2, 3]
print(a)  # [1, 2, 3]

b = ["How", "are", "you?", 4, 5]
print(b[3])  # 4 (0 based)
print(b[-3]) # you? (from end, 1 based)
```

_3. Tuple_

- Ordered and **immutable** collection
- **Once created, tuple elements cannot be modified**
- Store multiple items in a single variable
- Elements in a list can be of different data types and are accessed using indexes

> **Note:** A tuple with a single element must include a trailing comma, otherwise Python treats it as a normal value instead of a tuple

Examples:

```python
t1 = (1,)
print(type(t1))  # <class 'tuple'>

t2 = ('How', 'are', 'you?', 1, 2)
print(t2[3])  # 1 (0 based)
print(t2[-3]) # you? (from end, 1 based)
```

### Boolean Data Type

- Represents one of two values: `True` or `False`
- Used in conditions and comparisons
- Represented by the `bool` class

Examples:

```python
print(type(True))  # <class 'bool'>
print(type(False)) # <class 'bool'>
```

_Truthy and Falsy Values_

- Values that evaluate to `True` or `False` in a Boolean context
- When used in conditions, truthy values behave like `True`, falsy values behave like `False`

```python
if 1:
  print("1 is truthy") # 1 is truthy

if not 0:
  print("0 is falsy")  # 0 is falsy
```

### Set Data Type

- Unordered and mutable collection
- Store **unique** elements
- Since unordered, elements cannot be accessed using indexes
- Elements are usually accessed by iterating through the set using a loop

Examples:

```python
s1 = {"a", "a", "b", "c", "b"}
print(s1)  # {'b', 'a', 'c'} - unordered and unique

s2 = {"Geeks", "For", "Geeks"}
for i in s2:
  print(i)  # Geeks \n For
```

> **Note:** Sets in Python are unordered, so the order of elements when printed may vary each time the code is run

### Dictionary Data Type

- Used for storing data in `key:value` pairs
- Each `key` in a dictionary must be **unique**
- Values are accessed using their keys with square brackets `[]` or `get()` method

> **Note:** Dictionary keys are **case sensitive**, the same name but different cases of key will be treated distinctly

Examples:

```python
d = {1: 'How', 2: 'are', 3: 'you?'}
print(d[1])     # How
print(d.get(2)) # are
```

# Operators

## [Types of Operators in Python](https://www.geeksforgeeks.org/python/python-operators/)

| Type                            | Operators             |
| ------------------------------- | --------------------- |
| Arithmetic Operators            | + - \* / // % \*\*    |
| Comparison/Relational Operators | > < == != >= <=       |
| Logical Operators               | and, or, not          |
| Bitwise Operators               | & \| ~ ^ >> <<        |
| Assignment Operators            | = += -= \*= %=        |
| Identity Operators              | is, is not            |
| Membership Operators            | in, not in            |
| Ternary Operator                | x if condition else y |

### [Arithmetic Operators](https://www.geeksforgeeks.org/python/python-arithmetic-operators/)

> The division operator (`/`) returns a floating-point result, while floor division (`//`) returns an integer result

Examples:

```python
a = 15
b = 4

print("Addition:", a + b)         # Addition: 19
print("Subtraction:", a - b)      # Subtraction: 11
print("Multiplication:", a * b)   # Multiplication: 60
print("Division:", a / b)         # Division: 3.75
print("Floor Division:", a // b)  # Floor Division: 3
print("Modulus:", a % b)          # Modulus: 3
print("Exponentiation:", a ** b)  # Exponentiation: 50625 (15^4)
```

### [Comparison/Relational Operators](https://www.geeksforgeeks.org/python/python-object-comparison-is-vs/)

```python
a = 13
b = 33

print(a > b)   # False
print(a < b)   # True
print(a == b)  # False
print(a != b)  # True
print(a >= b)  # False
print(a <= b)  # True
```

### [Logical Operators](https://www.geeksforgeeks.org/python/python-logical-operators/)

- Perform **Logical AND**, **Logical OR** and **Logical NOT** operations
- Used to combine conditional statements

The precedence of Logical Operators in Python is as follows -

1. Logical not
2. Logical and
3. Logical or

```python
a = True
b = False

print(a and b) # False
print(a or b)  # True
print(not a)   # False
```

### [Bitwise Operators](https://www.geeksforgeeks.org/python/python-bitwise-operators/)

- Act on bits
- Perform bit-by-bit operations
- Used to operate on binary numbers

Bitwise Operators in Python are -

1. Bitwise AND (`&`)
2. Bitwise OR (`|`)
3. Bitwise XOR (`^`)
4. Bitwise NOT (`~`)
5. Bitwise right shift (`>>`)
6. Bitwise left shift (`<<`)

_Bitwise AND (`&`):_

It takes two equal-length bit patterns (both 8 bit or 16 bit etc.) as parameters, the two-bit integers are compared, if both the bits in the compared positions are 1 then resulting bit is 1, if not then 0.

Example -

X = 7= (111)<sub>2</sub> and Y = 4 = (100)<sub>2</sub>

Then X & Y = (100)<sub>2</sub> = 4

_Bitwise OR (`|`):_

It takes two equal-length bit patterns (both 8 bit or 16 bit etc.) as parameters, the two-bit integers are compared, if both the bits in the compared positions are 0 then resulting bit is 0, if not then 1.

Example -

X = 7= (111)<sub>2</sub> and Y = 4 = (100)<sub>2</sub>

Then X | Y = (111)<sub>2</sub> = 7

_Bitwise XOR (`^`):_

Also known as the exclusive OR operator. It compares corresponding bits of two operands and returns true if and only if exactly **one of the operands is true**.

Example -

X = 7= (111)<sub>2</sub> and Y = 4 = (100)<sub>2</sub>

Then X ^ Y = (011)<sub>2</sub> = 3

_Bitwise NOT (`~`):_

- It is a unary operator
- Returns one's complement of the operand
- If negative number comes then it performs two's complement to store the negative representation
- 0 in sign bit is positive number, 1 in sign bit is negative number
- [Reference tutorial](https://youtu.be/O9_-C7tlHgI)

Example 1 -

```python
a = 4
print(~a)  # -5
```

```
    Sign Bit
 a =    0     1 0 0
~a =    1     0 1 1

Since it is a negative value (1 in sign bit), 2's complement must be done

1's complement (sign bit remains same, other bits get reversed):

Sign Bit
    1     0 1 1
    1     1 0 0  <== 1's complement

2's complement (add 1 to 1's complement):

Sign Bit
    1     1 0 0  <== 1's complement
    1  +      1
=================
    1     1 0 1  <== 2's complement

1 for sign bit means negative value, and (101) = 5 in integer format, hence final answer is -5.
```

Example 2 -

```python
a = 5
print(~a)  # -6
```

```
    Sign Bit
 a =    0     1 0 1
~a =    1     0 1 0

Since it is a negative value (1 in sign bit), 2's complement must be done

1's complement (sign bit remains same, other bits get reversed):

Sign Bit
    1     0 1 0
    1     1 0 1  <== 1's complement

2's complement (add 1 to 1's complement):

Sign Bit
    1     1 0 1  <== 1's complement
    1  +      1
=================
    1     1 1 0  <== 2's complement

1 for sign bit means negative value, and (110) = 6 in integer format, hence final answer is -6.
```

Example 3 -

```python
a = -4
print(~a)  # 3
```

```
    Sign Bit
a =     1     1 0 0

Since it is a negative value (1 in sign bit), at first 2's complement must be done

1's complement (sign bit remains same, other bits get reversed):

Sign Bit
    1     1 0 0
    1     0 1 1  <== 1's complement

2's complement (add 1 to 1's complement):

Sign Bit
    1     0 1 1  <== 1's complement
    1  +      1
=================
    1     1 0 0  <== 2's complement

Now, reverse the bits (1's complement) to get the final answer -

Sign Bit
    1     1 0 0
================
    0     0 1 1

0 for sign bit means positive value, and (011) = 3 in integer format, hence final answer is 3.
```

Example 4 -

```python
a = -5
print(~a)  # 4
```

```
    Sign Bit
a =     1     1 0 1

Since it is a negative value (1 in sign bit), at first 2's complement must be done

1's complement (sign bit remains same, other bits get reversed):

Sign Bit
    1     1 0 1
    1     0 1 0  <== 1's complement

2's complement (add 1 to 1's complement):

Sign Bit
    1     0 1 0  <== 1's complement
    1  +      1
=================
    1     0 1 1  <== 2's complement

Now, reverse the bits (1's complement) to get the final answer -

Sign Bit
    1     0 1 1
================
    0     1 0 0

0 for sign bit means positive value, and (100) = 4 in integer format, hence final answer is 4.
```

> [!IMPORTANT]
> Note the below pattern here -
>
> ~a ==>
>
> - if a is positive then answer is always -1 \* (a + 1)
> - if a is negative then answer is always -1 \* (a - 1)

_Bitwise Shift_

- These operators are used to shift the bits of a number left or right thereby **multiplying or dividing the number by two** respectively
- **They can be used when we have to multiply or divide a number by two**

_Bitwise Right Shift (`>>`)_

- Shifts the bits of the number to the right and fills the vacated bit positions on the left with 0s (or with 1s for negative numbers)
- As a result, similar effect as of dividing the number with some power of two

Example 1 -

```
a = 10 = 0000 1010 (Binary)
a >> 1 = 0000 0101 = 5 <== final answer
```

Example 2 -

```
a = -10 = 1111 0110 (Binary)
a >> 1  = 1111 1011 = -5 <== final answer
```

_Bitwise Left Shift (`<<`)_

- Shifts the bits of the number to the left and fills 0 on voids on the right
- **Similar effect as of multiplying the number with some power of two**

Example 1 -

```
a = 5  = 0000 0101 (Binary)
a << 1 = 0000 1010 = 10
```

Example 2 -

```
b = -10 = 1111 0110 (Binary, since negative take 2's complement of 1010 to get 0110)
b << 1  = 1110 1100 = -20 (since negative take 2's complement of 01100, which is 10100 = 20)
```

### [Assignment Operators](https://www.geeksforgeeks.org/python/assignment-operators-in-python/)

- Used for assigning values to the variables
- Assign the value of the right side of the expression to the left side operand

Examples -

```python
a = 10
b = a
print(b) # 10
b += a
print(b) # 20 (10 + 10)
b -= a
print(b) # 10 (20 - 10)
b *= a
print(b) # 100 (10 * 10)
b <<= a
print(b) # 102400 (10 << 10)
```

### [Identity Operators](https://www.geeksforgeeks.org/python/python-membership-identity-operators-not-not/)

- `is` and `is not`
- Both are used to check if two values are located on the same part of the memory
- **Two variables that are equal do not imply that they are identical**
- `is = True` if the operands are identical; `is not = True` if the operands are not identical

Example -

```python
a = 10
b = 20
c = a

print(a is not b) # True
print(a is c)     # True
```

### [Membership Operators](https://www.geeksforgeeks.org/python/python-membership-identity-operators-not-not/)

- `in` and `not in`
- Test whether a value or variable is in a sequence
- `in = True` if value is found in the sequence; `not in = True` if value is not found in the sequence

Example -

```python
x = 24
y = 20
my_list = [10, 20, 30, 40, 50]

# x is NOT present in given list
if (x not in my_list):
  print("x is NOT present in given list")
else:
  print("x is present in given list")

# y is present in given list
if (y in my_list):
  print("y is present in given list")
else:
  print("y is NOT present in given list")
```

### [Ternary Operator](https://www.geeksforgeeks.org/python/ternary-operator-in-python/)

- Evaluate something based on a condition being true or false
- Added to Python in version 2.5
- Allows testing a condition in a single line replacing the multiline if-else, making the code compact

> Syntax: [on_true] if [expression] else [on_false]

Example -

```python
a, b = 10, 20
min = a if a < b else b

print(min) # 10
```

### [Operator Precedence and Associativity](https://www.geeksforgeeks.org/python/precedence-and-associativity-of-operators-in-python/)

- Determine the priorities of the operator

_Operator Precedence_

- Determine which operation to perform first in an expression with more than one operator with different precedence

Example -

```python
expr = 10 + 20 * 30
print(expr) # 610
name = "Alex"
age = 0

# Hello! Welcome.
if name == "Alex" or name == "John" and age >= 2: # name == "John" and age >= 2 is evaluated first since 'and' takes precedence
  print("Hello! Welcome.")
else:
  print("Good Bye!!")
```

_Operator Associativity_

- If an expression contains two or more operators with the same precedence then Operator Associativity is used to determine the sequence of operation
- It can either be Left to Right or from Right to Left

Example -

```python
print(100 / 10 * 10) # 100.0
print(5 - 2 + 3)     # 6
print(5 - (2 + 3))   # 0
print(2 ** 3 ** 2)   # 512 (3 ** 2 = 9; 2 ** 9 = 512)
```

# [Keywords](https://www.geeksforgeeks.org/python/python-keywords/)

- Special reserved words part of the language itself
- They define the rules and structure of Python programs
- We cannot use them as names for our variables, functions, classes or any other identifiers

## List of all Python keywords

```python
import keyword
print("The list of keywords are : ")
print(keyword.kwlist)
```

> The list of keywords are:
> _['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']_

## Categorization of the Keywords

| Category              | Keywords                                                                               |
| --------------------- | -------------------------------------------------------------------------------------- |
| Value Keywords        | True, False, None                                                                      |
| Operator Keywords     | and, or, not, is, in                                                                   |
| Control Flow Keywords | if, else, elif, for, while, break, continue, pass, try, except, finally, raise, assert |
| Function and Class    | def, return, lambda, yield, class                                                      |
| Context Management    | with, as                                                                               |
| Import and Module     | import, from                                                                           |
| Scope and Namespace   | global, nonlocal                                                                       |
| Async Programming     | async, await                                                                           |

# [Conditional Statements](https://www.geeksforgeeks.org/python/conditional-statements-in-python/)

## If Statement

```python
age = 20
if age >= 18:
  print("Eligible to vote.") # Eligible to vote.
```

## Short Hand if

- Write if statements in a single line
- Used when only one statement needs to be executed

```python
age = 19
if age > 18: print("Eligible to Vote.") # Eligible to Vote.
```

## If else Statement

```python
age = 10
if age <= 12:
  print("Travel for free.") # Travel for free.
else:
  print("Pay for ticket.")
```

## If-elif-else Statement

```python
age = 25

if age <= 12:
  print("Child.")
elif age <= 19:
  print("Teenager.")
elif age <= 35:
  print("Young adult.") # Young adult.
else:
  print("Adult.")
```

## Nested if-else Statement

```python
age = 70
is_member = True

if age >= 60:
  if is_member:
    print("30% senior discount!") # 30% senior discount!
  else:
    print("20% senior discount.")
else:
  print("Not eligible for a senior discount.")
```

## Conditional Expression (Ternary Operator)

```python
age = 20
s = "Adult" if age >= 18 else "Minor"
print(s) # Adult
```

Refer [here](#ternary-operator) for more details.

## Match-Case Statement

```python
number = 2

match number:
  case 1:
    print("One")
  case 2 | 3:
    print("Two or Three") # Two or Three
  case _:
    print("Other number")
```

# [Loops](https://www.geeksforgeeks.org/python/loops-in-python/)

## For Loop

- Iterate over a sequence such as a list, tuple, string or [range](https://www.geeksforgeeks.org/python/python-range-function/)
- Executes a block of code once for each item in the sequence

Example -

```python
n = 4
for i in range(0, n):
  print(i) # 0, 1, 2, 3
```

_Iterating by Index of Sequences_

Iterate through sequence elements using their index values with the help of [range()](https://www.geeksforgeeks.org/python/python-range-function/) and [len()](https://www.geeksforgeeks.org/python/python-len-function/).

```python
a = ["how", "are", "you?"]
for idx in range(len(a)):
  print(a[idx]) # how are you?
```

## While Loop

```python
cnt = 0
while (cnt < 3):
  cnt = cnt + 1
  print("Hello Alien") # Hello Alien Hello Alien Hello Alien
```

_Infinite While Loop_

```python
while (True):
  print("Hello there") # Hello there Hello there Hello there...
```

## Nested Loops

```python
for i in range(1, 5):
  for j in range(i):
    print(i, end=' ')
  print()

# 1
# 2 2
# 3 3 3
# 4 4 4 4
```

## [Loop Control Statements](https://www.geeksforgeeks.org/python/break-continue-and-pass-in-python/)

- It helps control the execution of loops (for or while)
- It lets us modify the default behavior of the loop, such as stopping it early, skipping an iteration, or doing nothing temporarily
- Python supports the following control statements:
  - **Break** statement
  - **Continue** statement
  - **Pass** statement

_Break Statement_

- Used to exit or “break” out of a loop prematurely, before the loop has iterated through all its items or reached its condition
- When the break statement is executed, the program immediately exits the loop, and the control moves to the next line of code after the loop

```python
# Using For Loop
for i in range(5):
  if i == 3:
    break  # Exit the loop when i is 3
  print(i) # 0 1 2

# Using While Loop
i = 0
while i < 5:
  if i == 3:
    break  # Exit the loop when i is 3
  print(i) # 0 1 2
  i += 1
```

_Continue Statement_

- It forces to execute the next iteration of the loop while skipping the rest of the code inside the loop for the current iteration only
- When the continue statement is executed in the loop, the code inside the loop following the continue statement will be skipped for the current iteration and the next iteration of the loop will begin

```python
for i in range(5):
  if i == 3:
    continue  # Skip the rest of the code for i = 3
  print(i) # 0 1 2 4
```

_Pass Statement_

- It is a null operation or a placeholder
- Used when a statement is syntactically required but we don’t want to execute any code
- It does nothing but allows us to maintain the structure of our program

```python
for i in range(5):
  if i == 3:
    pass  # Placeholder for future code
  print(i) # 0 1 2 3 4
```

## [Eliminating Loop](https://www.geeksforgeeks.org/python/eliminating-loop-from-python-code/)

# [Functions](https://www.geeksforgeeks.org/python/python-functions/)

# [OOP Concepts](https://www.geeksforgeeks.org/python/python-oops-concepts/)

# [Exception Handling](https://www.geeksforgeeks.org/python/python-exception-handling/)

# Practical Examples

## 1. Swapping Two Variables without a temporary variable

```python
a, b = 5, 10
print(a, b)  # 5 10
a, b = b, a
print(a, b)  # 10 5
```

## 2. Counting Characters in a String

```python
word = "Python"
length = len(word)
print("Length of the word:", length)  # Length of the word: 6
```

# Resources

- [learnpython.org](https://www.learnpython.org/)
- [GFG](https://www.geeksforgeeks.org/python/python-programming-language-tutorial/)
