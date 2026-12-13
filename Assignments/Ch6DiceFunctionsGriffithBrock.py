"""
Brock Griffith
Assignment: Dice Rolling in Functions
"""
import random

#Define function with a default value
def rolldie(sides = 6):
    #generate a number inside the range 1 and sides + 1, twice
    roll1 = random.randrange(1, sides + 1)
    roll2 = random.randrange(1, sides + 1)
    #create the summation of the two rolls, and convert to indicate which number is the total
    total = "Total: " + str(roll1 + roll2)

    return roll1, roll2, total

#ask user
question = input("Are the dice you are about to roll six sided? ").lower()

#test user input
if question == "yes":
    print(rolldie())
elif question == "no":
    #get sides from user
    userinput = input("How many sides does the die you are about to roll have? ").lower()
    #convert and send user input to function
    print(rolldie(int(userinput)))
else:
    print("bad response")
