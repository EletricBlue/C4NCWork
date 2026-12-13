"""
Brock Griffith
Assignment: Dice Rolling in Functions
"""
import random

#Define function with a default value
def rolldie(sides = 6):
    #generate a number inside the range 1 and sides + 1; and return
    return random.randrange(1, sides + 1)

question = input("is the die you are about to roll six sided? ").lower()

if question == "yes":
    print(rolldie())
elif question == "no":
    userinput = input("How many sides does the die you are about to roll have? ").lower()
    print(rolldie(int(userinput)))
else:
    print("bad response")
