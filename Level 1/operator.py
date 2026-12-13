#arithmetic operators are used to perform mathematical operations on numbers. The basic arithmetic operators in Python are:
# + (addition) -> adds two numbers
# - (subtraction) -> subtracts the second number from the first
# * (multiplication) -> multiplies two numbers
# / (division) -> divides the first number by the second and returns a float
# % (modulus) -> returns the remainder of the division of the first number by the second
# ** (exponentiation) -> raises the first number to the power of the second
# // (floor division) -> divides the first number by the second and returns the largest integer


# a=int(input("Enter the first number: "))
# b=int(input("Enter the second number: "))
# print("Addition:", a+b)    #addition of two numbers -> returns the sum of a and b
# print("Subtraction:", a-b)  #subtraction of two numbers -> returns the difference of a and b
# print("Multiplication:", a*b)   #multiplication of two numbers -> returns the product of a and b
# print("Division:", a/b)  #division of two numbers -> returns the quotient as a float
# print("Modulus:", a%b)   #modulus of two numbers -> returns the remainder of the division of a by b
# print("Exponentiation:", a**b)  #exponentiation of two numbers -> returns the result of raising a to the power of b
# print("Floor Division:", a//b)  #floor division of two numbers -> returns the quotient as an integer

#Simple Calculator

# a=int(input("Enter the first number: "))
# b=int(input("Enter the second number: "))
# addition=a+b
# subtraction=a-b
# multiplication=a*b
# division=a/b
# modulus=a%b
# exponentiation=a**b
# floor_division=a//b
# print("Addition:", addition)   
# print("Subtraction:", subtraction)  
# print("Multiplication:", multiplication)  
# print("Division:", division)  
# print("Modulus:", modulus)  
# print("Exponentiation:", exponentiation) 
# print("Floor Division:", floor_division) 

#Remainder % Practice
#the modulus operator (%) returns the remainder of the division of one number by another. It is often used to determine if a number is even or odd, or to find the remainder when dividing by a specific value.

# a=int(input("Enter the number: "))
# remainder=a%2
# print("Remainder when", a, "is divided by 2 is:", remainder)

#comparison operators are used to compare two values. The basic comparison operators in Python are:
# == (equal to) -> returns True if the values are equal, otherwise returns False
# != (not equal to) -> returns True if the values are not equal, otherwise returns False
# > (greater than) -> returns True if the left value is greater than the right value
# < (less than) -> returns True if the left value is less than the right value
# >= (greater than or equal to) -> returns True if the left value is greater than or equal to the right value
# <= (less than or equal to) -> returns True if the left value is less than or equal to the right value

#Compare two numbers

# x=int(input("Enter the first number: "))
# y=int(input("Enter the second number: "))
# equal = x == y
# not_equal = x != y
# greater_than = x > y
# less_than = x < y
# greater_than_or_equal = x >= y
# less_than_or_equal = x <= y
# print("x == y:", equal)
# print("x != y:", not_equal)
# print("x > y:", greater_than)
# print("x < y:", less_than)
# print("x >= y:", greater_than_or_equal)
# print("x <= y:", less_than_or_equal)

#Student Passing Check

# passing_score = 40
# student_score = int(input("Enter the student's score: "))
# marks_obtained = student_score >= passing_score
# marks_not_obtained = student_score < passing_score
# marks_equal_to_passing = student_score == passing_score
# marks_not_equal_to_passing = student_score != passing_score
# print("Student's score is greater than or equal to passing score:", marks_obtained)
# print("Student's score is less than passing score:", marks_not_obtained)
# print("Student's score is equal to passing score:", marks_equal_to_passing)
# print("Student's score is not equal to passing score:", marks_not_equal_to_passing)

#Age Eligibility Challenge

# minimum_age = 18
# age = int(input("Enter your age: "))
# age_eligibility = age >= minimum_age
# age_not_eligibility = age < minimum_age
# age_greater_than = age > minimum_age
# age_equal_to_eligibility = age == minimum_age
# age_not_equal_to_eligibility = age != minimum_age
# print("You are eligible to vote:", age_eligibility)
# print("You are not eligible to vote:", age_not_eligibility)
# print("Your age is greater than the eligibility age:", age_greater_than)
# print("Your age is equal to the eligibility age:", age_equal_to_eligibility)
# print("Your age is not equal to the eligibility age:", age_not_equal_to_eligibility)

#logical operators are used to combine conditional statements. The basic logical operators in Python are:
# and -> returns True if both statements are true
# or -> returns True if at least one statement is true
# not -> returns True if the statement is false, and False if the statement is true

#and operator example
# age = 20
# has_id=True
# is_eligible = age >= 18 and has_id
# print("Is the person eligible to vote?", is_eligible)

#or operator example
# age = 15
# has_id=True
# is_eligible = age >= 18 or has_id
# print("Is the person eligible to vote?", is_eligible)

#not operator example
# age = 20
# has_id=False
# is_eligible = not has_id
# print("Is the person eligible to vote?", is_eligible)

#Driving Eligibility

# x=int(input("Enter your age: "))
# has_license=input("Do you have a driving license? (yes/no): ")
# is_eligible = x >= 18 and has_license.lower() == "yes"   #lower method is used so that when te user enters "Yes" or "YES" or "yEs" it will be converted to "yes" and the condition will be true.It makes the input case-insensitive.
# print("Are you eligible to drive?", is_eligible)

#Entry Permission

# has_student_id=input("Do you have a student ID? (yes/no): ")
# has_event_pass=input("Do you have an event pass? (yes/no): ")
# is_eligible = has_student_id.lower() == "yes" or has_event_pass.lower() == "yes"
# print("Are you eligible to enter the event?", is_eligible)

#Student

student = input("Are you a student? (yes/no): ")
is_student = student.lower() == "yes"
is_not_student = not is_student
print("Is the person a student?", is_student)
print("Is the person not a student?", is_not_student)