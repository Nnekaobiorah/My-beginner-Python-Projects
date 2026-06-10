import random  # imports random module to generate random selections

# character sets used to build passwords
character = "!@#$%^&*()_"  # special characters
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # uppercase letters
lowercase = "abcdefghijklmnopqrstuvwxyz"  # lowercase letters
digit = "0123456789"  # numbers

# ask user how many passwords they want to generate
quantity = input("How many passwords do you want to generate?: ")

# validation loop: ensures user enters only numbers
while not quantity.isdigit():
    print("Enter only digits")
    quantity = input("How many passwords do you want to generate?: ")

# convert valid input into integer number of passwords to generate
rounds = int(quantity)

# main loop to generate multiple passwords
while rounds != 0:

    # ask user for password length
    length = input("Enter your desired password length: ")

    # validation: ensure length is numeric
    while not length.isdigit():
        print("Please enter only digits")
        length = input("Enter your desired password length: ")

    # ask if uppercase letters should be included
    upper = input("Include uppercase letters? (y/n): ").lower()

    # validation: ensure only y or n is entered
    while not upper in "yn":
        print("Enter only (y or n)")
        upper = input("Include uppercase letters? (y/n): ").lower()

    # ask if lowercase letters should be included
    lowerr = input("Include lowercase letters? (y/n): ").lower()

    # validation for lowercase choice
    while not lowerr in "yn":
        print("Enter only (y or n)")
        lowerr = input("Include lowercase letters? (y/n): ").lower()

    # ask if digits should be included
    digits = input("Include numbers? (y/n): ").lower()

    # validation for digits choice
    while not digits in "yn":
        print("Enter only (y or n)")
        digits = input("Include numbers? (y/n): ").lower()

    # ask if special characters should be included
    char = input("Include special charcters? (y/n): ").lower()

    # validation for special characters choice
    while not char in "yn":
        print("Enter only (y or n)")
        char = input("Include special charcters? (y/n): ").lower()

    # string that will store all allowed characters
    passwrdgen = ""

    # string that will store generated password
    password = ""

    # build character pool based on user choices
    if upper == "y":
        passwrdgen += uppercase
    if lowerr == "y":
        passwrdgen += lowercase
    if digits == "y":
        passwrdgen += digit
    if char == "y":
        passwrdgen += character

    # check if user selected no character types
    if upper == "n" and lowerr == "n" and digits == "n" and char == "n":
        print("Password cannot be generated. Please add at least three options")

    # convert length input into integer
    lent = int(length)

    # generate password (only runs if pool is not empty)
    while passwrdgen != "":

        # build password character by character
        for i in range(0, lent):
            select = random.choice(passwrdgen)  # pick random character
            password += select  # add it to password

        # display generated password
        print(f"Your generated password is {password}")

        # exit inner loop after generating one password
        break

    # decrease number of passwords left to generate
    rounds -= 1