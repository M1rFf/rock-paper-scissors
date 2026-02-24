choice = input("Rock, paper, or scissors? (type ur answer in all lowercase):  ")
import random
choices = ['rock', 'paper', 'scissors']
computer = random.choice(choices)
situation = ""

if choice == "rock":
    if computer == "rock":
        situation = "tie"
    elif computer == "paper":
        situation = "lose"
    else:
        situation = "win"
elif choice == "paper":
    if computer == "rock":
        situation = "win"
    elif computer == "paper":
        situation = "tie"
    else:
        situation = "lose"
elif choice == "scissors":
    if computer == "rock":
        situation = "lose"
    elif computer == "paper":
        situation = "win"
    else:
        situation = "tie"
else:
    print("make sure u typed ur choice in all lowercase")

print("Your move: " + choice + "   Computer move: " + computer)
if situation == "win":
    print("You won")
elif situation == "tie":
    print("Tie")
elif situation == "lose":
    print("You lose")
else:
    print("Error ocurred, please try again")