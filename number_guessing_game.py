

# Number Guessing Game
# The user has to guess the number selected by the computer.

import random

# Main loop to allow multiple rounds
while True:

    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)

    # Initialize the attempt counter
    attempts = 0

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100.")

    # Loop until the user guesses the correct number
    while True:
        try:
            # Take guess from the user
            guess = int(input("Enter your guess: "))

            # Count each valid guess
            attempts += 1

            # Check the guess
            if guess < secret_number:
                print("Too low! Try a higher number.")

            elif guess > secret_number:
                print("Too high! Try a lower number.")

            else:
                print("Congratulations! You guessed the correct number.")
                print("The number was:", secret_number)
                print("Total attempts:", attempts)
                break

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    # Ask the user if they want to play another round
    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break
