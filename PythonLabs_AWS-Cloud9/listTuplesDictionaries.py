"""
Working with Lists,Tuples and Dictionaries
"""
#Defining a list
myFruitList=["apple","banana","orange"]
print(myFruitList)
print(type(myFruitList))
#Accessing a list by position
print((myFruitList[0]))
print(myFruitList[1])
print((myFruitList[2]))
#Changing the values in a list
myFruitList[2]="cherry"
print(myFruitList)
#Defining a tuple
myFinalAnswerTuple=("apple","banana","pineapple")
print((myFinalAnswerTuple))
print((type(myFinalAnswerTuple)))
#Accessing a tuple by position
print((myFinalAnswerTuple[0]))
print((myFinalAnswerTuple[1]))
print((myFinalAnswerTuple[2]))
#Defining a dictionary
myFavouriteDictionary={
    "A":"apple",
    "B":"banana",
    "C":"cherry"
}
print((myFavouriteDictionary))
print((type(myFavouriteDictionary)))
#Accessing a dictionary by name
print(myFavouriteDictionary["A"])