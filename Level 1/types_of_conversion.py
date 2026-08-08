#str -> int

import pprint


x="24"
x=int(x)
print(x)

#int -> float

x=24
x=float(x)
print(x)

#no -> str

x=24
x=str(x)
print(x)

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