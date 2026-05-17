print("The numbers on the board represents the position of the letters (row and col)")
board = [
    ["00","01","02"],
    ["10","11","12"],
    ["20","21","22"]
]

for row in board:
    print(" | ".join(row))
    print("_"*9)

print("Select between X and 0")
player1 = input("Enter your selction as player 1: ")
player2 = input("Enter your selction as player 2: ")

moves = 0
player1_score = 0
player2_score = 0
while moves != 8:
    print("First player's turn")
    player1_playrow = input("Enter your position representing row in one digit (0-2): ")
   
    if len(player1_playrow) != 1:
        print("Please enter only one digit")
        player1_playrow = input("Enter your position representing row in one digit (0-2): ")
    player1_playcol = input("Enter your position representing column in one digit(0-2): ")
    
    if len(player1_playcol) != 1:
        print("Please enter only one digit")
        player1_playcol = input("Enter your position representing column in one digit(0-2): ")
   
    player1_playrow = int(player1_playrow)
    player1_playcol = int(player1_playcol)
    board[player1_playrow][player1_playcol] = player1
    moves += 1
    print("Second's player's turn")
    
    player2_playrow = input("Enter your position representing row in one digit(0-2): ")
    
    if len(player2_playrow) != 1:
        print("Please enter only one digit")
        player2_playrow = input("Enter your position representing row in one digit(0-2): ")
    player2_playcol = input("Enter your position representing column in one digit (0-2): ")
    
    if len(player2_playcol) != 1:
        print("Please enter only one digit")
        player2_playcol = input("Enter your position representing column in one digit (0-2): ")
   
    player2_playrow = int(player2_playrow)
    player2_playcol = int(player2_playcol)
    board[player2_playrow][player2_playcol] = player2
    moves += 1

    if board[0][0] == board[1][0] == board[2][0]:
       print("win")
       break
    if board[0][1] == board[1][1] == board[2][1]:
       print("win")
       break
    if board[0][2] == board[1][2] == board[2][2]:
       print("win")
       break
    if board[0][0] == board[0][1] == board[0][2]:
       print("win")
       break
    if board[1][0] == board[1][1] == board[1][2]:
       print("win")
       break
    if board[2][0] == board[2][1] == board[2][2]:
       print("win")
       break
    if board[0][0] == board[1][1] == board[2][2]:
       print("win")
       break
    if board[0][2] == board[1][1] == board[2][0]:
       print("win")
       break
    print(moves)

for row in board:
    print(" | ".join(row))
    print("_" * 9)



