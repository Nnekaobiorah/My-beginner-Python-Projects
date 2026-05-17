import random
print("Welcome to the random number guessing game. \n You will be asked to create your guessing range by selecting the minimum and maximum range.")
range_min = int(input("Enter a minimum number for your guessing range: "))
range_max = int(input("Enter a maxiimum number for your guessing range: "))
count = 0
number = random.randint(range_min, range_max)
while count < 10:
    guess = int(input("Guess a number within your selected range: "))
    count += 1
    if guess == number:
      print("Congratulations! You guessed the number in", count, "attempts.")
      break
    elif count == 10:
       print("You are out of attempts. \n The number is", number)
    elif guess < number:
      print("Too low! Try again.")
    else:
      print("Too high! Try again.")