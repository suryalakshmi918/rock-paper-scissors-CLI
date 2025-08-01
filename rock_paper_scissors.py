#Python first project
#Rock paper scissors game
import random
def game_play():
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
            print(f"computer chose: {computer_choice}")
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
            play_again = input("Play again? (yes/no)").lower()
            if play_again == "yes":
                break
            elif play_again == "no":
                print("-------final score-------")       
                print("player score: ", player_score)
                print("computer score: ", computer_score)
                return
            else:
                print("Invalid input! choose whether yes or no")
game_play()