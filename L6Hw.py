import random

numbers = [1, 5, 8, 12, 20, 25, 30]
chosen_number = random.choice(numbers)

guess = int(input("guess the number: "))

if guess > chosen_number:
    print("your guess is higher than the chosen number")
elif guess < chosen_number:
    print("your guess is smalleer than the chosen number")
else:
    print("congrats! you guessed the number!")







































