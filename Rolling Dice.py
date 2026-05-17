import random
Roll = input("Roll the dice? (Yes or No): ")
AllRoll = Roll.capitalize()
count_roll = 0

while True:
    if AllRoll == "Yes":
        count_roll += 1
        Number_of_dice = int(input("How many dice do you want to roll: "))
        if Number_of_dice == 1:
            dice1 = random.randint(1, 6)
            print(dice1)
        if Number_of_dice == 2:
            dice1= random.randint(1, 6)
            dice2= random.randint(1, 6)
            print(dice1, dice2)
        Roll2 = input("Roll the dice? (Yes or No): ")
        AllRoll2 = Roll2.capitalize()
        if AllRoll2 == "No":
            print("You rolled the dice", count_roll, "times")
            print("Thank you for playing")
            break
    if AllRoll == "No":
        print("Thank you for playing")
        break
