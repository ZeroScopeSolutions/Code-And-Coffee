import random


possible_actions = ["rock", "paper", "scissors"]

while True:
    action = input("Choose your action (rock, paper, scissors): ").lower()
    random_actions = random.choice(possible_actions)

    print(f"\nYou chose {action}, computer chose {random_actions}.\n")

    if action == random_actions:
        print(f"Both players selected {action}. It's a tie!")
    elif action == "rock":
        if random_actions == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose.")
    elif action == "paper":
        if random_actions == "rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cuts paper! You lose.")
    elif action == "scissors":
        if random_actions == "paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")
    else:
        print("Invalid action. Please choose rock, paper, or scissors.")

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break