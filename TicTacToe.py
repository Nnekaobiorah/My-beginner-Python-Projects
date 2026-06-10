# message explaining how the board positions work
print("The numbers on the board represents the position of the letters (row and col)")

# function to create the initial empty tic-tac-toe board
def create_board():
    board = [
      ["00","01","02"],  # row 0
      ["10","11","12"],  # row 1
      ["20","21","22"]   # row 2
    ]
    return board  # return the board structure


# function to display the board in a readable format
def display_board(board):
    for row in board:
      print(" | ".join(row))  # join row elements with separators
      print("_" * 9)  # print separator line


# function to let players choose X or O
def player_selection():
   print("Select between X and O")

   # player 1 chooses symbol
   player1 = input("Enter your selction as player 1: ").upper()

   # validate player 1 selection
   if player1 in ["X","O"]:

      # player 2 chooses symbol
      player2 = input("Enter your selction as player 2: ").upper()

      # validate player 2 selection
      if player2 in ["X","O"]:

         # check if both players selected same symbol
         if player1 == player2:
            print("This letter has been selected by player1.")
      else:
         print("Your selection must be X or O")

   else:
      print("Your selection must be X or O")

   # return both player choices
   return player1, player2


# function to get board position input from a player
def board_position(player1):
   print(f"{player1} player's turn")

   # ask player for position input (row and column)
   position = input("Enter your position representing one digit for row and one digit for column (0-2): ")

   # validate input length and range
   if len(position) != 2 or not (0 <= int(position[0]) <= 2 and  0 <= int(position[1]) <= 2):
      print("Please enter only two  digits within the range")

      # ask again if invalid
      position = input("Enter your position representing one digit for row and one digit for column (0-2): ")

   return position


# function to update the board with player moves
def  update_board(board, position1,position2,selection):

   # loop through board rows and columns
   for row in range(3):
    for col in range(3):

       # replace position with player 1 symbol
       if board[row][col] == position1:
          board[row][col] = selection[0]

       # replace position with player 2 symbol
       elif board[row][col] == position2:
          board[row][col] = selection[1]

   # display updated board
   for row in board:
       print(" | ".join(row))
       print("_"*9)


# function to check for a winner or tie
def winner(newboard, selection, player1_score, player2_score):

   board = newboard  # reference board
   player1 = selection[0]  # player 1 symbol
   player2 = selection[1]  # player 2 symbol

   # all possible winning combinations
   winning_positions = [

        # Rows
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],

        # Columns
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],

        # Diagonals
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]]
   ]

   # check each winning combination
   for combo in winning_positions:

        # check if all values in combo are the same
        if combo[0] == combo[1] == combo[2]:

            # if player 1 wins
            if combo[0] == player1:
                player1_score += 1  # increase score

                print(f"Player 1 wins!")
                print(f"Player 1 score: {player1_score}")
                print(f"Player 2 score: {player2_score}")

                return True, player1_score, player2_score

            # if player 2 wins
            elif combo[0] == player2:
                player2_score += 1  # increase score

                print(f"Player 2 wins!")
                print(f"Player 1 score: {player1_score}")
                print(f"Player 2 score: {player2_score}")

                return True, player1_score, player2_score

   # check for tie condition
   filled = 0

   # count filled positions
   for row in board:
        for item in row:

            if item in ["X", "O"]:
                filled += 1

   # if board is full and no winner
   if filled == 9:
        print("It's a tie!")
        return True, player1_score, player2_score

   # game continues if no winner or tie
   return False, player1_score, player2_score


# initialize scores
player1_score = 0
player2_score = 0


# main game loop (allows multiple games)
while True:

   board = create_board()  # create new board each game
   display = display_board(board)  # show board
   selection = player_selection()  # get player symbols
   moves = 9  # total moves available
   gameover = False  # track game state

   # game round loop
   while moves != 0 and not gameover:

      # player 1 move
      position1 = board_position(selection[0])
      moves -= 1

      # player 2 move
      position2 = board_position(selection[1])
      moves -= 1

      # update board with both moves
      updated_board = update_board(board, position1, position2, selection)

      # check if game is over
      gameover, player1_score, player2_score = winner(board, selection, player1_score, player2_score)

   # ask if players want to continue
   contd = input("Do you want to play again?: ").upper()

   # end game if user says no
   if contd == "NO":
         print("Thank you for playing")
         break