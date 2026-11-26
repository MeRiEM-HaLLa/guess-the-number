
import random

def guess_the_number():
    print("\n" + "=" * 35)
    print("       WELCOME TO THE GAME")
    print("=" * 35)

    secret_number = random.randint(1, 100)
    attempts = 0

    print("\nI chose a number between 1 and 100.")
    print("Can you guess it?")

    while True:
        guess = input("\nEnter your guess: ")

        if not guess.isdigit():
            print("Please enter a valid number!")
            continue

        guess = int(guess)
        attempts += 1

        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print("\nCongratulations! You won!")
            print("The number was:", secret_number)
            print("Your attempts:", attempts)
            break

    print("\nThanks for playing!")

guess_the_number()
