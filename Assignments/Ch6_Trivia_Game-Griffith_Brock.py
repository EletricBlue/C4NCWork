"""
Brock Griffith
Assignment:  Trivia Game
"""

#Call a function for the FIRST trivia question, multiple choice
def question_one():
    global SCORE
    options = ("a", "b", "c", "d")

    while True:
        print("What is the capitol of France?")
        print("A. Paris \nB. Brussels \nC. Rome \nD. London")
        answer = input("Your Answer: ").lower()

        #update score within the function
        if answer == "a":
            print("Correct! you get +3 points")
            SCORE += 3
            return
        elif answer in options:
            print("Incorrect! you lose 1 point")
            SCORE -= 1
        else:
            print("Bad input...\n")

#have a second function for the SECOND question, pass the score as a parameter
def question_two(userScore):
    options = ("a", "b", "c", "d")
    print(userScore)
    while True:
        print("Which cell organelle generates ATP, which the cell uses as energy?")
        print("A. Cell Wall \nB. Mitochondria \nC. Nucleus \nD. Ribosomes")
        answer = input("Your Answer: ").lower()

        #update score within the function
        if answer == "b":
            print("Correct! you get +3 points")
            userScore += 3
            return userScore
        elif answer in options:
            print("Incorrect! you lose 1 point")
            userScore -= 1
        else:
            print("Bad input...\n")
    #when done, return the score



#MAIN
#Set the player's score to zero in the main program
SCORE = 0
question_one()

#print updated score from main from first question
print("Your current score is", str(SCORE) + ", you have one more question left")

#call second question function
finalScore = question_two(SCORE)

#print final score and end
print("Congrats! You end this trivia game with", str(finalScore) + " points.")