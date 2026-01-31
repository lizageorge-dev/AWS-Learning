#Define a list with different types
mixedTypeList=[1,2,1.2,"abc"]
#Use a for loop statement to traverse the list and print the data type for each item in the list:
for item in mixedTypeList:
    print("{} is of type {}".format(item,type(item)))