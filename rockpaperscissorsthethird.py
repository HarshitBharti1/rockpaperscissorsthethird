import random

options = ["r", "p", "s"]

user_choice = input("Choose rock, paper, or scissors (r, p, s): ")

computer_choice = random.choice(options)

print("You chose: ",user_choice)
print("your dumb computer chose: ",computer_choice)

if user_choice == computer_choice:
    print("alright we are getting somewhere")
elif user_choice == "rock" and computer_choice == "scissors":
    print("a computer doesnt know rock beats scissors, you win")
elif user_choice == "paper" and computer_choice == "rock":
    print("paper absolutely demolishes rock, you win")
elif user_choice == "scissors" and computer_choice == "paper":
    print("AI is so dumb bro, you win")
else:
    print("BRO HOW?!")