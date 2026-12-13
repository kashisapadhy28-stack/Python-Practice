#Type casting means converting a value from one data type into another data type.
#it has two types:
#1) Implicit Type Conversion (Type Casting)- python automatically converts one data type into another data type without any user involvement. This is also known as type coercion. For example, if you add an integer and a float, Python will automatically convert the integer into a float before performing the addition.
#2) Explicit Type Conversion (Type Casting)-

#str -> int

import pprint


x="24"
x=int(x)
print(x)

#float -> int
a = 10.8
b = int(a)  #int() removes the decimal part. It does not round the number.
print(b)
print(type(b))


#int -> float

x=24
x=float(x)
print(x)

#string -> float
x="24.5"
x=float(x)
print(x)

#int -> str
x=24
x=str(x)
print(x)

#Boolean Conversion — bool()
#Empty values generally evaluate to False, while non-empty values generally evaluate to True.
a = 1
b = 0
print(bool(a))
print(bool(b))

#Complex Conversion — complex()- Converts a number or string to a complex number.
x = 5
y = complex(x)
print(y)

#Convert & Calculate

age="20"
age=int(age)
marks="85"
marks=int(marks)
height="5.2"
height=float(height)
print("Age:", age)
print("Marks:", marks)
print("Height:", height)
print(type(age))
print(type(marks))
print(type(height))
print("Total:", age+marks+height)

#Number → String

age=20
percentage=85.5
age=str(age)
percentage=str(percentage)
print("Age:", age)
print("Percentage:", percentage)
print(type(age))
print(type(percentage))
print("Total:", age+percentage) #O/P=2085.5 as both are strings, so it will concatenate the values instead of adding them.

#Type Conversion Challenge

price = "500"
quantity = "5"
price = int(price)
quantity = int(quantity)
total_cost = price * quantity
print("Total Cost:", total_cost)
print("Price:", price)
print("Quantity:", quantity)
print(type(price))
print(type(quantity))
print(type(total_cost)) #O/P=25 as both are integers, so it will multiply the values instead of concatenating them.