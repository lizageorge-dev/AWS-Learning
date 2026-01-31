#Working with the if statement
userReply=input("Do you need help in shipping package?")
print(userReply)
if userReply=="yes":
    print("We can help with shipping!")
#Working with the else statement
else:
    print("Please let us know, when you need help")
#Working with the elif statement
userReply=input("Would you like to buy an envelope, buy stamps or make a copy?(Enter Stamps,envelope or copy)")
if userReply=="stamps":
           print("We have many stamp designs to choose from")
elif userReply=="envelope":
            print("We have many tpe of envelopes")
elif userReply=="copy":
           copies=input("How many copies?")
           print(f'here is your {copies} copies')
else:
      print("Thank You, Visit again")