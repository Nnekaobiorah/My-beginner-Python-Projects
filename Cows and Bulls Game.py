import random  # imports random module to generate random numbers

# initialize game variables
rounds = 0  # counts number of attempts
cows = 0    # counts correct numbers in wrong positions
bulls = 0   # counts correct numbers in correct positions

# introduction message
print("I have generated a set of numbers with different digits. Try to guess it.")

# user selects difficulty level
level = input("Enter the level you want to play (easy, medium, hard): ").lower()

# list that will store the random unique numbers
unique = []

# generate number set based on difficulty level
if level == "easy":
    # easy mode: 4 digits (1–9)
    for digit in range(4):
        num = random.randint(1,9)  # generate random number
        while num in unique:       # ensure number is not repeated
             num = random.randint(1,9)
        unique.append(num)         # add number to list

elif level == "medium":
    # medium mode: 6 digits (0–9)
    for digit in range(6):
        num = random.randint(0,9)
        while num in unique:
             num = random.randint(0,9)
        unique.append(num)

elif level == "hard":
    # hard mode: 8 digits (0–9)
    for digit in range(8):
        num = random.randint(0,9)
        while num in unique:
             num = random.randint(0,9)
        unique.append(num)

# main game loop (runs until user wins or attempts run out)
while True:

    # get user's guess as a string
    guess = (input(f"Please enter your guess with the length of {len(unique)} with a space in between each digit: "))

    # split input into a list based on spaces
    checkguess = guess.split()

    # validate that each entry is a digit
    for digit in checkguess:
        if not digit.isdigit():
            print("Please enter only digits")
            # stops checking further digits if invalid input is found
            break

    # re-split guess into list (redundant but kept as in original code)
    checkguess = guess.split()

    # check if number of digits matches required length
    if len(checkguess) != len(unique):
        print(f"Please enter only {len(unique)} digits with a space in between them")

    # re-split again (kept as in original code)
    checkguess = guess.split()

    # convert each string digit into an integer
    for digit in range(len(checkguess)):
        checkguess[digit] = int(checkguess[digit])

    # compare guess with the generated number list
    for number in range(len(unique)):

        # correct number in correct position
        if unique[number] == checkguess[number]:
            bulls += 1

        # correct number but wrong position
        elif checkguess[number] in unique:
            cows += 1

    # increase attempt counter
    rounds += 1

    # display result of current attempt
    print(f"{bulls} bulls, {cows} cows")
    print("Try again. you have 4 more attempts left")

    # check if player has guessed correctly
    if bulls == len(unique):
        print('You guessed the set of numbers correctly')
        break

    # reset counters for next round
    cows = 0
    bulls = 0

    # end game after 5 attempts
    if rounds == 5:
        print(f"The correct set of numbers is {unique}")
        print("Thank you for playing.")
        break