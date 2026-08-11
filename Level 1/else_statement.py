#else statement is used when both the conditions are false.
#You can have multiple elif, but generally one if and at most one else.
#First higher/specific conditions.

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