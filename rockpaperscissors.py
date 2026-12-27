import random

def play_game():

    choices = ["rock", "paper", "scissors"]

    user_score = 0
    computer_score = 0

    print("\n===== ROCK PAPER SCISSORS GAME =====")

    while True:

        print("\nChoose your option:")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")
        print("4. Exit")

        user_choice = input("\nEnter your choice: ")

        if user_choice == "4":
            break

        if user_choice not in ["1", "2", "3"]:
            print("Invalid choice! Try again.")
            continue

        user = choices[int(user_choice) - 1]

        computer = random.choice(choices)

        print("\nYour Choice:", user)
        print("Computer Choice:", computer)

        if user == computer:
            print("Result: It's a Tie!")

        elif (
            (user == "rock" and computer == "scissors") or
            (user == "paper" and computer == "rock") or
            (user == "scissors" and computer == "paper")
        ):
            print("Result: You Win!")
            user_score += 1

        else:
            print("Result: Computer Wins!")
            computer_score += 1

        print("\n----- SCOREBOARD -----")
        print("Your Score:", user_score)
        print("Computer Score:", computer_score)

    print("\n===== FINAL SCORE =====")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)
    print("Thanks for playing!")


play_game()