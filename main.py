# 1) Create the board dictionary
theBoard = {
    '7': ' ', '8': ' ', '9': ' ',
    '4': ' ', '5': ' ', '6': ' ',
    '1': ' ', '2': ' ', '3': ' '
}

# 2) Create empty list for keys
board_keys = []

# 3) Store all keys
for key in theBoard:
    board_keys.append(key)

# 4) Function to print board
def printBoard(board):
    print(board['7'] + '|' + board['8'] + '|' + board['9'])
    print("-+-+-")
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print("-+-+-")
    print(board['1'] + '|' + board['2'] + '|' + board['3'])

# 5) Main game function
def game():
    turn = 'X'
    count = 0

    # 7) Game loop
    for i in range(10):
        printBoard(theBoard)
        print("It's your turn,", turn, ". Move to which place?")

        move = input()

        # 8) Validate move
        if move in theBoard and theBoard[move] == ' ':
            theBoard[move] = turn
            count += 1
        else:
            print("That place is already filled or invalid!\nMove to which place?")
            continue

        # 9) Check winner after 5 moves
        if count >= 5:
            # Horizontal
            if theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ':
                winner = turn
                break
            elif theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ':
                winner = turn
                break
            elif theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ':
                winner = turn
                break

            # Vertical
            elif theBoard['7'] == theBoard['4'] == theBoard['1'] != ' ':
                winner = turn
                break
            elif theBoard['8'] == theBoard['5'] == theBoard['2'] != ' ':
                winner = turn
                break
            elif theBoard['9'] == theBoard['6'] == theBoard['3'] != ' ':
                winner = turn
                break

            # Diagonal
            elif theBoard['7'] == theBoard['5'] == theBoard['3'] != ' ':
                winner = turn
                break
            elif theBoard['1'] == theBoard['5'] == theBoard['9'] != ' ':
                winner = turn
                break
        else:
            winner = None

        # 10) Tie condition
        if count == 9:
            printBoard(theBoard)
            print("Game Over.")
            print("It's a Tie!")
            break

        # 11) Switch turns
        turn = 'O' if turn == 'X' else 'X'

    # If someone wins
    if count >= 5 and winner:
        printBoard(theBoard)
        print("\nGame Over.\n")
        print("****", winner, "won. ****")

    # 12) Restart option
    restart = input("Do you want to play again? (y/n): ")
    if restart.lower() == 'y':
        for key in board_keys:
            theBoard[key] = ' '
        game()

# 13) Run game
if __name__ == "__main__":
    game()