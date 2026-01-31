"""
Working with string data type
"""
#Defining string variable
myString="This is string"
print(myString)
#Extend the Python script by using the built-in function type() to get the data type of the variabl
print(type(myString))
#To convert the return value of type into a string, use the str() built-in function:
print(myString + " is of the type" +str(type(myString)))
#Create two strings and then concatenate
firstString="water"
secondString="fall"
thirdString=firstString+secondString
print(thirdString)
#Working with input strings
name=input("What is your name?")
print(name)
#Formatting output strings
color=input("What is your favourite color? ")
animal=input("What is your fovourite animal? ")
print("{}, you lke a {} {}".format(name,color,animal))