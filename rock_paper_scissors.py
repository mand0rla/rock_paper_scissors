import random

options = ["rock", "paper", "scissors"]

while True:

    user_choice = input("\nTo play, enter rock, paper, or scissors, or 'q' to quit: ").lower()

    if user_choice == "q":
        print("Buh-bye")
        break

    if user_choice not in options:
        print("Nope, try again.")
        continue

    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        result = "What are the chances? It's a tie!"

    elif(
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        result = "Winner, winner! Chicken dinner!"

    else:
        result = "Sorry, Charlie! You lose!"

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    print(result)