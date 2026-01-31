#Working with a while loop
import random
print("Welcome to the Guess the no!")
print("The rule are simple. I will think of a number, and you will try to guess it.")
#Place the cursor on the next line after the second print() statement. Next, enter a statement that will generate a random number between 1 and 10 by using the randint() function of the random module
number=random.randint(1,10)
guessRight=False
while(guessRight!=True):
     guessAns=input("Guess a number between 1 and 10  ")
     if int(guessAns)==number:
        print(f'The random number is {number}. And you guessed same number and won')
        guessRight=True
     else:
         print(f'You guessed {guessAns} . Sorry it is wrong, try again')

#In Python, you can include a large amount of functionality in a few words. This feature makes Python relatively easy to write compared to other programming languages, but it can also make Python code more difficult to read. In this activity, you will use the for statement, but you will also spend some time analyzing it after you see it run.
print("Count to 10")
for x in range(0,11):
 print(x)