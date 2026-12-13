#variables= values get stored in variables and they can be used later in the program. Variables are like containers that hold data. In Python, you can create a variable by assigning a value to it using the equals sign (=). For example:
#Rule: 1) Variable names can contain letters, numbers, and underscores, but they cannot start with a number. Variable names are case-sensitive, meaning that age and Age would be considered different variables. 
#Rule: 2) there should not contain any spaces in variable names. If you want to use multiple words in a variable name, you can use underscores to separate them. For example, my_variable is a valid variable name, but my variable is not.
#syntax: variable_name = value

age = 20
print(age) #O/P =20 as age doesn't have any quotes around it, it is treated as a number. If we put quotes around it, it will be treated as a string.

#Assigning multiple variables
name,age,height = "Kashisa Jagabandhu Padhy", 20, 5.2
print(name)
print(age)
print(height)
a=b=c=10
print(a)
print(b)
print(c)

name = "Kashisa Jagabandhu Padhy"
age = 20
height = 5.2
print(name)
print(age)
print(height)

notebook = 30
pen = 20
drawing_book = 120
dance_accessories = 250
print("Total Cost of All Items=", notebook + pen + drawing_book + dance_accessories)

name = "Kashisa Jagabandhu Padhy"
age = 20
college = "Atharva College of Engineering"
branch = "EXTC"
year = 3
print("My name is:",name)
print("My age is:",age)
print("I study in",college)
print("I am in",year,"year of",branch,"branch.")

maths = 85
physics = 90
chemistry = 88
total_marks = maths + physics + chemistry
average_marks = total_marks / 3
print("Average Marks:", average_marks)

Notebook = 80
Pen = 30
Drawing_book = 120
Dance_accessories = 250
Total_Cost = Notebook + Pen + Drawing_book + Dance_accessories
print("Notebook=₹", Notebook)
print("Pen=₹", Pen)
print("Drawing book = ₹", Drawing_book)
print("Dance accessories = ₹", Dance_accessories)
print("Total Cost of All Items=", Total_Cost)

#Updating a variable
balance = 1000
print("Initial balance:", balance)
balance = balance + 500  # Adding 500 to the existing balance
print("Updated balance:", balance)

a=10
b=20
print("Before swapping: a =", a, "b =", b)
print("After swapping: a =", b, "b =", a)  # Swapping values using a temporary variable
