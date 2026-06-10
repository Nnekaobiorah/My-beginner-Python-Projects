import random  # imports random module to generate dice rolls

# get player names
player1 = input("Enter the first player's name: ")
player2 = input("Enter the second player's name: ")

# set target scores for each player
player1_target = int(input(f"{player1} Set your target score: "))
player2_target = int(input(f"{player2} Set your target score: "))

# initialize scores and round counter
player1_score = 0
player2_score = 0
rounds = 0

# main game loop (runs until a break condition is met)
while True:

    # PLAYER 1 TURN
    play1 = input(f"{player1}'s turn \n Roll the dice? (Y/N): ").lower()

    if play1 == "y":
        # roll dice for player 1
        roll = random.randint(1, 6)
        player1_score += roll  # add roll to score

        print(f"You rolled {roll}")

        # if player rolls 1, they lose all points
        if roll == 1:
            player1_score -= player1_score
            print(f"{player1} lost all points")

        # check if player reached their target score
        if player1_score == player1_target:
            print(f"You have reached your target score {player1_target} points")

    # if player 1 ends turn OR has no score
    if play1 == "n" or player1_score == 0:
        print(f"{player1} scored {player1_score} points in this turn ")

        # PLAYER 2 TURN starts inside nested loop
        while True:
            play2 = input(f"{player2}'s turn \n Roll the dice? (Y/N): ").lower()

            if play2 == "y":
                # roll dice for player 2
                roll2 = random.randint(1, 6)
                player2_score += roll2

                print(f"You rolled {roll2}")

            # if player 2 ends turn OR has no score
            elif play2 == "n" or player2_score == 0:
                print(f"{player2} scored {player2_score} in this turn")
                rounds += 1  # increase round counter
                break  # exit player 2 loop

            # if player rolls a 1, they lose all points
            if roll2 == 1:
                player2_score -= player2_score
                print(f"{player2} lost all points")

            # check if player 2 reached target score
            if player2_score == player2_target:
                print(f"You have reached your target score {player2_target} points")

    # WIN CONDITION CHECK (game ends if someone reaches 100)
    if player1_score == 100 or player2_score == 100:
        print("We have a winner.")
        print(f"{player1} total points is {player1_score} and {player2} total point is {player2_score}")

        # determine winner
        if player1_score == 100:
            print(f"The winner is {player1}.")
            break
        else:
            print(f"The winner is {player2}")
            break

    # after 5 rounds, ask if players want to continue
    if rounds == 5:
        playagain = input("Do you guys want to keep playing or end the game \n Enter K to play again or E to exit: ").lower()

        if playagain == "e":
            print("Thank you for playing.")
            break