import random

# Valid options
options = ["rock", "paper", "scissors"]

# User choice
user_choice = input("Enter rock, paper, or scissors: ").lower()

# Validate input
if user_choice not in options:
    print("Invalid input! Please choose rock, paper, or scissors.")
else:
    # Computer choice
    computer_choice = random.choice(options)

    # Output choices
    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Game Logic
    if user_choice == computer_choice:
        print("It's a tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print("You win!")
    else:
        print("Computer wins!")
