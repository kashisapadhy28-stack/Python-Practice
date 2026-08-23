#Student Performance Calculator

name = input("Enter your Name: ")
age = int(input("Enter your Age: "))

print("Enter marks for 3 Subjects:")

total = 0

for i in range(1, 4):
    marks = float(input(f"Subject {i}: "))
    total = total + marks

average = total / 3

print("\nName:", name)
print("Total Marks:", total)
print("Average Marks:", average)

if average >= 80:
    print("Result: Excellent")
elif average >= 60:
    print("Result: Good")
elif average >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")

if age >= 18:
    print("Age Category: Adult Student")
else:
    print("Age Category: Minor Student")