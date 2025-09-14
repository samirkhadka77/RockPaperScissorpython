import random

item_list = ["Rock", "paper", "scissor"]

user_choice = input("Please enter your choice: Rock , paper or scissor: ")
comp_choice = random.choice(item_list)

print(f" User's choice: {user_choice}, computer's choice: {comp_choice}")

if user_choice == comp_choice:
    print("Game tie")
elif user_choice == "Rock":
    if comp_choice == "paper":
        print("You win!")
    else:
        print("You lose!")
elif user_choice == "scissor":
    if comp_choice == "paper":
        print("You win!")
    else:
        print("You lose!")
elif user_choice == "paper":
    if comp_choice == "Rock":
        print("You win!")
    else:
        print("You lose!")

