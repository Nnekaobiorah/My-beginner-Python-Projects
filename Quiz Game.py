csv = open("quiz_questions.csv")
readcsv = csv.read()
#print(readcsv)
print("Choose your category: History, Science, or Geography")
category = input("Enter your category: ").capitalize()

if category in readcsv:
    print(readcsv[category])
#     Q1Answer = input("Your answer: ").lower()

#     print("Question 2: What is the largest planet in our solar system? \n A) Earth \n B) Jupiter \n C) Mars")
#     Q2Answer = input("Your answer: ").lower()
#     score = 0
# else:
#     print("Sorry, this category is not available yet.")

# if Q1Answer == "a":
#     print("correct!")
#     score += 1
# else:
#     print("Incorrect!")
# if Q2Answer == "b":
#     print("correct!")
#     score += 1
# else:
#     print("Incorrect!")
# print("Your final score: ", score)