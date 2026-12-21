# Number guessing
import random

top_of_range = int(input("Type a number: "))


guesses = 0

while True:
    random_number = random.randint(0, top_of_range)

    guesses += 1
    user_input = input("Make a guess: ")
    if user_input.isdigit():
        user_input = int(user_input)

    else:
        print("Type a number next time.")
        continue
    if user_input == random_number:
        print("HURRAY!!! You Got It.")
        break

    elif user_input > random_number:
        print("You were above the number")
    else:
        print("You were below the number")

print(f"You got it in {guesses} guesses")
