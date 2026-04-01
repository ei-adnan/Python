import random

def start_guessing_game():
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed_correctly = False

    print("I'm thinking of a number between 1 and 100. Can you guess it?")

    # Loop until the user gets it right
    while not guessed_correctly:
        try:
            user_guess = int(input("Enter your guess: "))
            attempts += 1

            if user_guess < secret_number:
                print("Too low!")
            elif user_guess > secret_number:
                print("Too high!")
            else:
                print(f"Correct! It took you {attempts} attempts.")
                guessed_correctly = True
        except ValueError:
            print("Please enter a valid whole number.")

if __name__ == "__main__":
    start_guessing_game()