import random

choices = ["rock", "paper", "scissors"]

user = input("Enter rock/paper/scissors: ")
computer = random.choice(choices)

print("Computer chose:", computer)

if user == computer:
    print("Draw")
elif (user == "rock" and computer == "scissors") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissors" and computer == "paper"):
    print("You win")
else:
    print("Computer wins")
