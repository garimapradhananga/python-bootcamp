import os

# Function to draw the board
def draw_board(spots):
    board = (f"|{spots[1]}|{spots[2]}|{spots[3]}|\n"
             f"|{spots[4]}|{spots[5]}|{spots[6]}|\n"
             f"|{spots[7]}|{spots[8]}|{spots[9]}|")
    print(board)

# Function to check whose turn it is (for marking X or O)
def check_turn(turn):
    return 'X' if turn % 2 == 0 else 'O'

# Function to check for a win
def check_winner(spots):
    # horizontal
    if (spots[1] == spots[2] == spots[3]) or \
       (spots[4] == spots[5] == spots[6]) or \
       (spots[7] == spots[8] == spots[9]):
        return True
    # vertical
    elif (spots[1] == spots[4] == spots[7]) or \
         (spots[2] == spots[5] == spots[8]) or \
         (spots[3] == spots[6] == spots[9]):
        return True
    # diagonal
    elif (spots[1] == spots[5] == spots[9]) or \
         (spots[3] == spots[5] == spots[7]):
        return True
    return False

def play_game():
    spots = {i: str(i) for i in range(1, 10)}
    playing, complete = True, False
    turn = 0
    prev_turn = -1

    while playing:
        os.system('cls' if os.name == 'nt' else 'clear')
        draw_board(spots)

        if prev_turn == turn:
            print("Please pick a different spot")
        prev_turn = turn

        player_num = (turn % 2) + 1  # 1 or 2
        print(f"Player {player_num}'s turn: Pick your spot or press q to quit")
        choice = input()

        if choice.lower() == 'q':
            playing = False
        elif choice.isdigit() and int(choice) in spots:
            spot = int(choice)
            if spots[spot] not in {"X", "O"}:
                spots[spot] = check_turn(turn)
                turn += 1
            else:
                print("Spot already taken! Press Enter to choose again.")
                input()
        else:
            print("Invalid input! Press Enter to choose again.")
            input()

        if check_winner(spots):
            playing, complete = False, True

        if turn > 8 and not complete:
            playing = False

    os.system('cls' if os.name == 'nt' else 'clear')
    draw_board(spots)

    if complete:
        winner_num = 1 if (turn - 1) % 2 == 0 else 2
        print(f"Congratulations! Player {winner_num} won 🎉")
    else:
        print("Both players have tied 🤝")

    play_again = input("Do you want to play again? (y/n): ").lower()
    if play_again == 'y':
        play_game()
    else:
        print("Thanks for playing!")

# Start the game
play_game()
