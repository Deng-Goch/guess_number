from random import randint
from sys import exit

def num_game():
    computer_winings = 0
    player_winings = 0
    game_count = 0

    player_name = str(input("What's your name?\n"))

    def play_guess_number_game():
        nonlocal computer_winings
        nonlocal player_winings
        nonlocal game_count
        
        print('\n')
        print(f"{player_name}, guess which number I am thinking of? ... 1, 2, or 3.")

        computer_number = randint(1,3)
    
        checker = True

        while checker == True:
            try:
                player_number = int(input(""))
                assert player_number > 0 and player_number < 4
                checker = False
            except ValueError:
                print("Please enter an integer for number.")
            except AssertionError:
                print("Please choose a either 1, 2 or 3.")

        game_count += 1

        if player_number == computer_number:
            player_winings += 1
            print(f"{player_name}, you chose {player_number}, I was thinking of {computer_number}. you won!")
            print(f"{player_name} winings {player_winings} / {game_count}: {round(((player_winings / game_count) * 100), 2)} %.")
            print(f"Computer winings {computer_winings} / {game_count}: {round(((computer_winings / game_count) * 100), 2)} %.\n")

        else:
            computer_winings += 1
            print(f"{player_name}, you chose {player_number}, I was thinking of {computer_number}, you lost.")
            print(f"Computer winings {computer_winings} / {game_count}: {round(((computer_winings / game_count) * 100), 2)} %.")
            print(f"{player_name} winings {player_winings} / {game_count}: {round(((player_winings / game_count) * 100), 2)} %.\n")

        print(f"Do you want to play again?")
        print(("Enter y/yes to continue, or q/queit to exit."))

        while True:
            replay_status = str(input())

            if replay_status.upper() == 'Y' or replay_status.upper() == 'YES':
                return play_guess_number_game()
            elif replay_status.upper() == 'Q' or replay_status.upper() == 'QUEIT':
                print(f"Thank you for playing {player_name}.\n")
                exit()
            else:
                print("Please enter either Y or Q:")
                
    return play_guess_number_game()