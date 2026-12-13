print("Hello!!")
print("My Name is Kashisa Jagabandhu Padhy")
print('I love doing Dance and Drawing.')
print(10,25,10+28)
print("Age:",20)

#printing my personal information and academic details

print("My Name is Kashisa Jagabandhu Padhy. I am 20 years old. I love doing Dance and Drawing. My age is 20.")
print("I study in Atharva College of Engineering.I am 3rd year student of EXTC Branch.")
print("I am learning Robotics and Artificial Intelligence.")

#printing marks in different subjects and calculating total and average marks

print("Maths:",85)
print("Physics:",90)
print("Chemistry:",88)
print("Total Marks:",85+90+88)
print("Average Marks:",(85+90+88)/3)

#printing cost of different items and calculating total cost

print("Notebook=₹80")
print("Pen=₹30")
print("Drawing book = ₹120")
print("Dance accessories = ₹250")
print("Total Cost of All Items=", 80+30+120+250)

#sep parameter - separator parameter in print() function is used to specify a string that will be inserted between the values being printed. By default, the separator is a space character. However, you can change it to any string you want.
print("Python", "Java", "C++")
print("Python", "Java", "C++", sep="-")
print("Python", "Java", "C++", sep=" | ")

#end parameter - end parameter in print() function is used to specify a string that will be printed at the end of the output. By default, the end parameter is set to a newline character (\n), which means that each print statement will start on a new line. However, you can change it to any string you want.
print("Hello", end=" ")
print("World!")

#f-string - f-string is a way to format strings in Python. It allows you to embed expressions inside string literals, using curly braces {}. The expressions are evaluated at runtime and the resulting values are inserted into the string.
name = "Kashisa"
age = 20
print(f"My name is {name} and I am {age} years old.")       

a = 10
b = 20
print(f"Sum = {a + b}")

#Formatting decimal values - You can use the :.2f format specifier to display a float value with 2 decimal places.(2f.1f,3f,4f,5f,6f,7f,8f,9f,10f)
price = 19.998451515
print(f"Price: ${price:.2f}")

#student results
name="Kashisa Jagabandhu Padhy"
maths=85
physics=90
chemistry=88
total=maths+physics+chemistry
average=total/3
print(f"Student Name: {name}")
print(f"Maths Marks: {maths}")
print(f"Physics Marks: {physics}")
print(f"Chemistry Marks: {chemistry}")
print(f"Total Marks: {total}")
print(f"Average Marks: {average:.2f}")  
