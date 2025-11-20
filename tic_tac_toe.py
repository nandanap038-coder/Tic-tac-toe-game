 #python project
 
board = [' ' for _ in range(9)]  # 3x3 board

def print_board():
    print(board[0], '|', board[1], '|', board[2])
    print('--+---+--')
    print(board[3], '|', board[4], '|', board[5])
    print('--+---+--')
    print(board[6], '|', board[7], '|', board[8])

def check_winner():
    # check rows
    if board[0] == board[1] == board[2] and board[0] != ' ':
        return True
    if board[3] == board[4] == board[5] and board[3] != ' ':
        return True
    if board[6] == board[7] == board[8] and board[6] != ' ':
        return True
    # check columns
    if board[0] == board[3] == board[6] and board[0] != ' ':
        return True
    if board[1] == board[4] == board[7] and board[1] != ' ':
        return True
    if board[2] == board[5] == board[8] and board[2] != ' ':
        return True
    # check diagonals
    if board[0] == board[4] == board[8] and board[0] != ' ':
        return True
    if board[2] == board[4] == board[6] and board[2] != ' ':
        return True
    return False

# Main game
player = 'x'
for i in range(9):
    print_board()
    print("Player", player, "turn")
    move = int(input("Enter position (1-9): ")) - 1

    if board[move] == ' ':
        board[move] = player
    else:
        print("That spot is already taken, try again!")
        continue

    if check_winner():
        print_board()
        print(" Player", player, "wins!")
        break

    if player == 'x':
        player = 'o'
    else:
        player = 'x'
else:
    print_board()
    print("It's a draw!")