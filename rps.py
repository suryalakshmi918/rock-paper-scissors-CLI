#Python first project
#Rock paper scissors game
import random
def print_final_score(player_score, computer_score):
    print("-------final score-------")       
    print("player score: ", player_score)
    print("computer score: ", computer_score)
    if player_score > computer_score:
        print(f"🏆Winner is: Player ({player_score} - {computer_score})")
    elif player_score == computer_score:
        print("🤝It's a tie between Player and computer!")
    else:
        print(f"🏆Winner is: Computer ({computer_score} - {player_score})")
        
def play_game():
    print("**ROCK PAPER SCISSORS GAME IN SIMPLE COMMAND LINES**")
    print("Welcome! Type 'rock', 'paper' or 'scissors' to play. Type 'quit' to exit. \n")
    choices = ["rock", "paper", "scissors"]
    player_score = 0
    computer_score = 0
    while True:
        player_choice = input("enter your choice: ").strip().lower()
        if player_choice == "quit":
            print("Thank you for playing!")
            break
        if player_choice not in choices:
            print("Invalid choice: Please choose rock, paper or scissors")
            continue
        else:
            computer_choice = random.choice(choices)
            print(f"Computer chose: {computer_choice}")
            if player_choice == computer_choice:
                print("It's a tie!")
            elif(
                (player_choice == "paper" and computer_choice == "rock") or
                (player_choice == "rock" and computer_choice == "scissors") or
                (player_choice == "scissors" and computer_choice == "paper")
            ):
                print("Player WINS!!!")
                player_score += 1
            else:
                print("Computer WINS!!!")
                computer_score += 1
        print(f"Score => Player: {player_score} | Computer: {computer_score}\n")
        while True:
            play_again = input("Play again? (yes/no)").strip().lower()
            if play_again in ["yes", "y"]:
                break
            elif play_again in ["no", "n"]:
                print_final_score(player_score, computer_score)
                return
            else:
                print("Invalid input! choose whether yes or no")
play_game()