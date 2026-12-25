import random

def play_game():
    print("\n===== ROCK PAPER SCISSORS =====")
    print("First player to win 3 rounds wins the game!")
    
    choices = ["rock", "paper", "scissors"]

    # Rules: What each move beats
    rules = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    player_score = 0
    computer_score = 0
    round_number = 1

    while player_score < 3 and computer_score < 3:
        print(f"\n----- Round {round_number} -----")
        print("Choose: Rock, Paper, or Scissors")

        player = input("Your choice (r/p/s): ").strip().lower()

        # Accept short forms
        short_forms = {
            "r": "rock",
            "p": "paper",
            "s": "scissors"
        }

        player = short_forms.get(player, player)

        if player not in choices:
            print("Invalid choice! Please try again.")
            continue

        computer = random.choice(choices)

        print(f"You chose: {player}")
        print(f"Computer chose: {computer}")

        if player == computer:
            print("It's a Tie!")

        elif rules[player] == computer:
            print("You win this round!")
            player_score += 1

        else:
            print("Computer wins this round!")
            computer_score += 1

        print(f"Score: You {player_score} - {computer_score} Computer")
        round_number += 1

    print("\n===== GAME OVER =====")

    if player_score == 3:
        print("Congratulations! You won the game!")
    else:
        print("Computer won the game! Better luck next time.")

    print(f"Final Score: You {player_score} - {computer_score} Computer")


while True:
    play_game()

    again = input("\nDo you want to play again? (yes/no): ").strip().lower()

    if again not in ["yes", "y"]:
        print("Thank you for playing!")
        break