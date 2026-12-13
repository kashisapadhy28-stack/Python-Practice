#Nested if-else means writing an if-else statement inside another if-else statement.
#syntax:
# if condition1:

#     if condition2:
#         statement1

#     else:
#         statement2

# else:
#     statement3

# age = 20
# has_id = True

# if age >= 18:
#     if has_id:
#         print("Entry allowed")

#College Lab Entry
# age = int(input("Enter yoyr age:"))
# has_id = input("Do you have a college ID?(yes/no)?:").lower()

# if age >= 18:
#     if has_id =="yes":
#         print("Lab Entry allowed")

#ATM Withdrawal
# pin=1234
# user_pin=int(input("Enter your Pin:"))
# user_balance=int(input("Enter your Balance:"))
# user_withdrawal=int(input("Enter your withdrawal amount:"))
# if user_pin == pin:
#     if user_balance >= user_withdrawal:
#         print("Withdrawal successful.")
#     else:
#         print("Insufficient balance.")
# else:
#     print("Incorrect PIN.")

#Student Exam Eligibility
attendance=float(input("Enter you attendance percentage:"))
fees=input("Have you paid your Fees?(yes/no)").lower()
if attendance>=75:
    if fees=="yes":
        print("You are eligible for the exam.")
    else:
        print("You are not eligible.")
else:
    print("You are not eligible due to low attendance.")