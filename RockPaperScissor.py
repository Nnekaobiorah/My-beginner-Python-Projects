import random
PAPER = "p"
ROCK = "r"
SCISSORS = "s"
options = ("r", "p", "s")
players = int(input("How many players? (1 or 2): "))
rounds = 5
your_score = 0
player2_score = 0
computer_score = 0
while True:
    
    if players == 1:
        your_choice = input("Rock, Paper, or scissors? Enter (r or p or s): ").lower()
        computer_choice = random.choice(options)
        print("You chose", your_choice)
        print("Computer chose", computer_choice)
        if your_choice == "PAPER" and (computer_choice == "ROCK"):
            print("You won")
            your_score += 1
        
        elif your_choice == "ROCK" and (computer_choice == "SCISSORS"):
            print("You won")
            your_score += 1
           
        elif your_choice == "SCISSORS" and (computer_choice == "PAPER"):
            print("You won")
            your_score += 1
            
        elif your_choice == computer_choice:
            print("it is a tie")
            
        else:
            print("You loose")
            computer_score += 1
            
        
        keep_playing = input("Do you want to keep playing? Enter (yes or no): ").lower()
        if keep_playing == "no":
            print("Thank you for playing")
            print("Your total score is", your_score)
        if your_score > computer_score:
            print("you are the overall winner")
            print("Your total score is", your_score)
        elif your_score == computer_score:
            print("There is no winner, it is a tie")
            print("Your total score is", your_score)
        else:
            print("The Computer is the overall winner", computer_score)
            print("Your total score is", your_score)
            break
            
    elif players == 2:
       your_choice = input("Rock, Paper, or scissors? Enter (ROCK or p or s): ").lower()
       player2 = input("Rock, Paper, or scissors? Enter (r or p or s): ").lower() 
       print("Player 1 chose", your_choice)
       print("Player 2 chose", player2)
       if your_choice == "PAPER" and (player2 == "ROCK"):
            print("Player 1 won")
            your_score += 1
            
       elif your_choice == "ROCK" and (player2 == "SCISSORS"):
            print("Player 1 won")
            your_score += 1
            
       elif your_choice == "SCISSORS" and (player2 == "PAPER"):
            print("Player 1 won")
            your_score += 1
            
       elif your_choice == player2:
            print("it is a tie")
            
       else:
            print("player 2 won")
            player2_score += 1
           
        
       keep_playing = input("Do you want to keep playing? Enter (yes or no): ").lower()
       if keep_playing == "no":
            print("Thank you for playing")
            print("Player 1 total score is", your_score)
            print("Player 2 total score is", player2_score)
       if your_score > player2_score:
            print("Player 1 is the overall winner")
            print("Player 1 total score is", your_score)
            print("Player 2 total score is", player2_score)
       elif your_score == player2_score:
            print("There is no winner, it is a tie")
            print("Player 1 total score is", your_score)
            print("Player 2 total score is", player2_score)
       else:
            print("Player 2 is the overall winner", player2_score)
            print("Player 1 total score is", your_score)
            print("Player 2 total score is", player2_score)
            break
            
