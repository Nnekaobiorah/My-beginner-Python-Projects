# string containing special characters
character = "!@#$%^&*()_"

# string containing all uppercase letters
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# string containing all lowercase letters
lower = "abcdefghijklmnopqrstuvwxyz"

# infinite loop to keep asking for password until it is strong enough
while True:

    # get password input from user
    passwrd = input("Enter your password: ")

    # check if password is too short
    if len(passwrd) < 8:
        print("Password strength: Very weak")
        print("Your password must be a minimum of 8 characters")

    # check if password contains only letters (no numbers)
    elif passwrd.isalpha():
        print("Password strength: weak")
        print("Your password must contain digits")

    # check if password contains only numbers (no letters)
    elif passwrd.isdigit():
        print("Password strength: weak")
        print("Your password must contain letters")

    # loop through each character in password to check for types
    for letter in passwrd:

        # check if character is a special character
        if letter in character:
            has_char = "True"

        # check if character is uppercase
        if letter in upper:
            has_upper = "True"

        # check if character is lowercase
        if letter in lower:
            has_lower = "True"

    # check if no special character was found
    if has_char != "True":
        print("Password strength: Medium")
        print("Your password must any special character(s)")

    # check if no uppercase letter was found
    elif has_upper != "True":
        print("Password strength: strong")
        print("Your password must contain uppercase letter(s)")

    # check if no lowercase letter was found
    elif has_lower != "True":
        print("Password strength: strong")
        print("Your password must contain lowercase letter(s)")

    # check if password contains at least one of each required type
    elif has_char == "True" and has_lower == "True" and  has_upper == "True":
        print("Password strength: very strong")
        break  # exit loop when strong password is entered