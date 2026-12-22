
# Number Guessing Game

import random

# Main game loop
while True:

    # Generate random number between 1 and 100
    secret_number = random.randint(1, 100)

    attempts = 0

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100!")

    # Guessing loop
    while True:

        try:
            guess = int(input("Enter your guess: "))

            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")

            elif guess < secret_number:
                print("Too Low! Try again.")

            elif guess > secret_number:
                print("Too High! Try again.")

            else:
                print("\nCongratulations! You guessed it!")
                print("Correct number:", secret_number)
                print("Total attempts:", attempts)
                break

        except ValueError:
            print("Invalid input! Enter a whole number.")

    # Ask user to play again
    play_again = input("\nDo you want to play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("Thank you for playing!")
        break

