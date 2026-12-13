#data types = A data type tells Python what kind of value is stored in a variable.Whole numbers, decimal numbers, text, and more. In Python, there are several built-in data types that you can use to store different kinds of data. 

#integer data type = whole numbers, both positive and negative, without any decimal point. In Python, you can create an integer variable by assigning a whole number to it. For example:
age = 20
marks = 85
print("Age:", age)
print("Marks:", marks)
print(type(age))

#float data type = decimal numbers, also known as floating-point numbers. In Python, you can create a float variable by assigning a decimal number to it. For example:

height = 5.2
weight = 58.0
print("Height:", height)
print("Weight:", weight)
print(type(height))
print(type(weight))

#string data type = text, which is a sequence of characters. In Python, you can create a string variable by enclosing the text in either single quotes (' ') or double quotes (" "). For example:

name = "Kashisa Jagabandhu Padhy"
college = 'Atharva College of Engineering'
print("Name:", name)
print("College:", college)
print(type(name))
print(type(college))

#boolean data type = represents one of two values: True or False.Notice that the first letters must be capitalized. In Python, you can create a boolean variable by assigning either True or False to it. For example:

is_student = True
is_graduated = False
print("Is Student:", is_student)
print("Is Graduated:", is_graduated)
print(type(is_student))
print(type(is_graduated))

#O/P:
# Age: 20
# Marks: 85
# <class 'int'>
# Height: 5.2
# Weight: 58.0
# <class 'float'>
# <class 'float'>
# Name: Kashisa Jagabandhu Padhy
# College: Atharva College of Engineering
# <class 'str'>
# <class 'str'>
# Is Student: True
# Is Graduated: False
# <class 'bool'>
# <class 'bool'>

#printing personal information and academic details using different data types

name="Kashisa Jagabandhu Padhy"
age = 20
height = 5.2
is_student = True
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))
print("My name is:",name)
print("My age is:",age) 
print("My height is:",height)
print("Am I a student?",is_student)

#printing marks in different subjects and calculating total and average marks using different data types

name = "Kashisa Padhy"       # String Data Type

maths = 85           # Integer Data Type
physics = 90         # Integer Data Type
chemistry = 80       # Integer Data Type

total = maths + physics + chemistry
average = total / 3

print("Student Name:", name)
print("Maths Marks:", maths)
print("Physics Marks:", physics)
print("Chemistry Marks:", chemistry)

print("Total Marks:", total)
print("Average Marks:", average)

a=10
b=20.5
c="20"
d=True
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print("the sum of a and b is:",a+b)

#printing 

name="Kashisa Jagabandhu Padhy"
age = 20
percentage = 85.5
is_student = True
has_job = False
print("Name:", name)
print("Age:", age)
print("Percentage:", percentage)
print("Is Student:", is_student)
print("Has Job:", has_job)
print("Data type of name:", type(name))
print("Data type of age:", type(age))
print("Data type of percentage:", type(percentage))
print("Data type of is_student:", type(is_student))
print("Data type of has_job:", type(has_job))

#Complex
k=2+3j
print(k)
print(type(k))

#list-A list is used to store multiple values in a single variable.Lists are written inside square brackets [ ].
my_list = [1, 2, 3, 4, 5]
print(my_list)
print(type(my_list))
#can also store different data types in one list.

student = ["Kashisa", 20, 85.5, True]
print(student)

#tuple-A tuple is used to store multiple values in a single variable, similar to a list. However, tuples are immutable, meaning their values cannot be changed after they are created. Tuples are written inside parentheses ( ).
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple)
print(type(my_tuple))

#Set-A set is used to store multiple values in a single variable. Sets are written inside curly braces { }.
my_set = {1, 2, 3, 4, 5}
print(my_set)
print(type(my_set))

#Notice that duplicate values are automatically removed. The order of set elements is not guaranteed.
numbers = {10, 20, 30, 10, 20}
print(numbers)
print(type(numbers))

#Dictionary-A dictionary is used to store data in key-value pairs. Each key is unique, and it is used to access the corresponding value. Dictionaries are written inside curly braces { }, with each key-value pair separated by a colon :.

my_dict = {"name": "Kashisa", "age": 20, "percentage": 85.5}
print(my_dict)
print(type(my_dict))

#None (NoneType)
#None represents the absence of a value.

my_none = None  
print(my_none)

result = None
print(result)
print(type(result))

