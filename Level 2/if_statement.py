#if statement is a conditional statement that allows you to execute a block of code only if a specified condition is true. It is commonly used in programming to control the flow of execution based on certain criteria.

#syntax of if statement:
#if condition:   (colon is used to indicate the start of the block of code that will be executed if the condition is true)
#    statement    (indentation tells that the print() is  inside the if statement block)

# age = int(input("Enter your age: "))
# if age >= 18:
#     print("You can vote")

#Marks 
# marks=int(input("Enter your marks: "))
# if marks>=40:
#     print("You have passed the exam")

#if + Logical Operator
# age = int(input("Enter your age:"))
# has_license = input("Do you have a driving license? (yes/no): ").lower()
# if age>=18 and has_license=="yes":
#     print("You can drive.")

#Shopping Discount
# total_amount = float(input("Enter the total amount of the purchase: "))
# discount = 100
# if total_amount >= 1000:
#     print("You are eligible for a discount.")
#     final_amount = total_amount - discount
#     print("Total cost after discount: ", final_amount)

#Write a program to check whether a person is eligible for a driving licence based on age 18 or above.
# age=int(input("Enter your age: "))
# if age>=18:
#     print("You are eligible for driving license.")
# else:
#     print("You are not eligible for driving license.")

#Write a program to check whether a student has scored exactly 100 marks.
# marks=int(input("Enter your marks: "))
# if marks==100:
#     print("you have scored full marks in the exam.")

#Compare Two Numbers
a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
if a>b:
    print("First number is greater than second number.")
else:
    print("Second number is greater than first number.")

