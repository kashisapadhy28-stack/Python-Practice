#string - it is a sequnce of characters enclosed within quotation marks. It is a data type in python. It is immutable. It is a collection of characters enclosed in single or double quotes. It can be created by using single quotes, double quotes, or triple quotes.

name = "Kashisa"
city = "Mumbai"
language = "Python"
print(type(name))
print(type(city))
print(type(language))

name = 'Python'  #single quotes
print(name)

name = "Python"  #double quotes
print(name)

#Triple Quotes-Used for multiline strings.
message = """Welcome to    
Python Programming
Let's Learn!"""
print(message)

#Positive indexing starts from 0; negative indexing starts from -1 at the end.
name = "PYTHON"
print(name[0])
print(name[1])
print(name[3])
print(name[-1])

#String Length — len()  - The len() function returns the total number of characters in a string, including spaces.
name = "Python"
print(len(name))

#String Concatenation- Concatenation means joining two or more strings.
#We use the + operator.

first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(full_name)

#String Repetition - Repetition means repeating a string multiple times. We use the * operator.
word = "Python "
print(word * 3)

#immutable - Strings are immutable, which means we cannot change the characters of a string once it is created. However, we can create a new string by modifying the existing one.
# name = "Python" 
# name[0] = "J"   This will raise an error because strings are immutable.
#solution for this: create a new string by concatenating the desired character with the rest of the string.
name = "Python"
new_name = "J" + name[1:]
print(new_name)

#Find the length of a string using len().
name="Kashisa is a Engineer who lives in Japan."
print(len(name))

#Join your first name and last name.
first_name = "Kashisa"
last_name = "Jagabandhu"
full_name = first_name + " " + last_name
print(full_name)

#Print a word five times using string repetition.
word = "Engineer "
print(word * 5)

#Create a multiline string containing your introduction.
introduction = """Hello, my name is Kashisa.
I am an Engineer and I live in Japan.
I enjoy learning new programming languages and exploring new technologies."""
print(introduction)
