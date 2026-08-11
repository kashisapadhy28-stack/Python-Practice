#Loops are used when we want to work the same thing again and again but without writing the code for that work.
#there are two types of loop:

#for loop:
#syntax:
# for variable in range(...):
    # repeated code
#eg:for i in range(1, 6):   
           #  [range(start, stop)] / [range(stop)] / [range(start, stop, step)]
           # 1 → start, included
           # 6 → stop, NOT included
    # print(i)

# for i in range(5):     #{range(5)= 0 1 2 3 4}
#     print("Hello")

#Print numbers from 1 to 10

# for i in range(1,11):
#     print(i)

#Sqaure of numbers 1 to 10
# for i in range(1,11):
#     print(i*i)

#Print multiplication table
# num=int(input("enter the number:"))

# for i in range(1,11):
#     print(i*num)

#Range:

#Even Numbers

# for i in range(2,21,2):
#     print(i)

#Countdown

# for i in range(10,0,-1):
#     print(i)

#Odd numbers in reverse

for i in range(19,0,-2):
    print(i)