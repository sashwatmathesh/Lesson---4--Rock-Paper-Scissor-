import random

random.random()

print("welcome to rock-paper=scissors vs ai!!!")

while True:
    output = ["rock", "paper", "scissor"]
    ai = random.choice(output)
    user = input("(to end enter: stop)choose between rock, paper and scissor: ")
    if user == "stop":
        break
    else:
        if user == "rock" and ai == "scissor":
            print("You win!")
        elif user == "rock" and ai == "paper":
            print("You lost :(")
        elif user == "scissor" and ai == "paper":
            print("You win!")
        elif user == "scissor" and ai == "rock":
            print("You lose :(")
        elif user == "paper" and ai == "rock":
            print("You win!")
        elif user == "paper" and ai == "scissor":
            print("You lose :(")
        elif user == ai:
            print("it is a draw")
        else:
            print("Enter a valid input")