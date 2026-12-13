#while loop is used for the infinite conditions it will run the code until the condition is true.
#syntax:
# while condition:
#     statement

# i = 1
# while i <= 5:
#     print(i)
#     i = i + 1

#flow:
# Starting:
# i = 1
# Check:
# 1 <= 5 → True
# Print 1
# Then:
# i = i + 1
# Now i = 2.
#again condition check:
# 2 <= 5 → True
# Finally:
# 5 <= 5 → True → print 5
# i = 6
# Then:
# 6 <= 5 → False
# Loop stop

#Print 1 to 10
# i=1
# while i<=10:
#     print(i)
#     i=i+1

#Print even numbers from 2 to 20
# i=2
# while i<=20:
#     print(i)
#     i=i+2

#Countdown
# i=10
# while i>=1:
#     print(i)
#     i=i-1

#Break- break helps us to stop the loop after the condition gets satisfy.

#Stop at 5
# i = 1
# while i <= 10:
#     print(i)
#     if i == 5:
#         break
#     i = i + 1

#Stop when user enters 0
# while True:
#     number = int(input("Enter a number: "))
#     if number == 0:
#         break
#     print(number)

#Find the first number divisible by 7
for i in range(1, 51):
    if i % 7 == 0:
        print(i)
        break

#continue-Skips the current iteration and moves to the next one.
for i in range(1, 6):

    if i == 3:
        continue

    print(i)

#pass-Does nothing; acts as a placeholder.
for i in range(1, 6):

    if i == 3:
        pass

    print(i)

#range() function generates a sequence of numbers. It can take one, two, or three arguments: start, stop, and step. The start argument is the first number in the sequence, the stop argument is the last number (exclusive), and the step argument is the difference between each number in the sequence. If only one argument is provided, it is treated as the stop argument, and the start argument defaults to 0. If two arguments are provided, they are treated as the start and stop arguments, and the step argument defaults to 1. If three arguments are provided, they are treated as the start, stop, and step arguments.

#syntax:range(stop)
for i in range(5):   #stops at 5, starts from 0
    print(i)

#syntax:range(start, stop)
for i in range(1, 6):    #stops at 6, starts from 1
    print(i)

#syntax:range(start, stop, step)
for i in range(2, 11, 2):   #stops at 11, starts from 2, increments by 2
    print(i)