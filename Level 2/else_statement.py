#elif statement is used when both the conditions are false.
#You can have multiple elif, but generally one if and at most one else.
#First higher/specific conditions.
#syntax:
# if condition1:
#     statement1

# elif condition2:
#     statement2

# elif condition3:
#     statement3

# else:
#     statement4


# marks=int(input("Enter your marks:"))
# if marks >= 80:
#     print("Excellent")
# elif marks >= 40:
#     print("Pass")
# else:
#     print("Fail")

#Grade Checker
# marks=float(input("Enter your Marks:"))
# if marks>=80:
#     print("Grade A")
# elif marks >= 60:
#     print("Grade B")
# elif marks >=40:
#     print("Grade C")
# else:
#     print("Fail")

#Age Category
# age=int(input("Enter your age:"))
# if age>=60:
#     print("Senior citizen.")
# elif age>=18:
#     print("Adult.")
# elif age>=13:
#     print("Teenager.")
# else:
#     print("Child.")

#Electricity Bill
unit=int(input("Enter Electricity Units:"))
if unit>500:
    print("Very High Usage.")
elif unit>=301:
    print("High Usage.")
elif unit>=101:
    print("Medium Usage.")
else:
    print("Low Usage.")

#Create a calculator using if-elif-else.
num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
operator = input("Enter the operator (+, -, *, /): ")
if operator == "+":
    result=num1+num2
    print("Result:", result)
elif operator == "-":
    result=num1-num2
    print("Result:", result)
elif operator == "*":
    result=num1*num2
    print("Result:", result)
elif operator == "/":
    if num2 != 0:
        result=num1/num2
        print("Result:", result)
    else:
        print("Error: Division by zero is not allowed.")