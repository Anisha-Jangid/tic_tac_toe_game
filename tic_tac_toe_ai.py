import math
board = [' ' for _ in range(9)]
HUMAN = 'X'
AI = 'O'
def print_board():
    print()
    for i in range(3):
        print(board[i*3], "|", board[i*3 + 1], "|", board[i*3 + 2])
        if i < 2:
            print("--+---+--")
    print()
def check_winner(player):
    win_positions = [
        (0,1,2), (3,4,5), (6,7,8),  
        (0,3,6), (1,4,7), (2,5,8), 
        (0,4,8), (2,4,6)           
    ]
    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False
def is_draw():
    return ' ' not in board
def minimax(is_maximizing):
    if check_winner(AI):
        return 1
    if check_winner(HUMAN):
        return -1
    if is_draw():
        return 0
    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = AI
                score = minimax(False)
                board[i] = ' '
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = HUMAN
                score = minimax(True)
                board[i] = ' '
                best_score = min(best_score, score)
        return best_score
def ai_move():
    best_score = -math.inf
    best_move = None
    for i in range(9):
        if board[i] == ' ':
            board[i] = AI
            score = minimax(False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                best_move = i
    board[best_move] = AI
def human_move():
    while True:
        try:
            move = int(input("Enter your move (0-8): "))
            if board[move] == ' ':
                board[move] = HUMAN
                break
            else:
                print("Position already taken.")
        except:
            print("Invalid input. Enter a number between 0 and 8.")
def play_game():
    print("Tic Tac Toe - Human vs AI")
    print("You are X, AI is O")
    print("Board positions are from 0 to 8")
    print_board()
    while True:
        human_move()
        print_board()
        if check_winner(HUMAN):
            print("You win!")
            break
        if is_draw():
            print("It's a draw!")
            break
        print("AI is making a move...")
        ai_move()
        print_board()
        if check_winner(AI):
            print("AI wins!")
            break
        if is_draw():
            print("It's a draw!")
            break
play_game()
