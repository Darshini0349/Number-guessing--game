"""
Project 2: Number Guessing Game
The computer picks a random number; the user tries to guess it
with hints (higher/lower) and a limited number of attempts.

Concepts practiced: random module, loops, conditionals, input validation.
"""

import random


def play_round(lower=1, upper=100, max_attempts=7):
    secret = random.randint(lower, upper)
    attempts = 0

    print(f"\nI'm thinking of a number between {lower} and {upper}.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        guess_raw = input(f"Attempt {attempts + 1}/{max_attempts} - Your guess: ").strip()

        if not guess_raw.isdigit():
            print("Please enter a valid whole number.\n")
            continue

        guess = int(guess_raw)
        attempts += 1

        if guess == secret:
            print(f"🎉 Correct! You guessed it in {attempts} attempt(s).")
            return True
        elif guess < secret:
            print("Too low.\n")
        else:
            print("Too high.\n")

    print(f"❌ Out of attempts. The number was {secret}.")
    return False


def main():
    print("=== Number Guessing Game ===")
    wins = 0
    rounds = 0

    while True:
        if play_round():
            wins += 1
        rounds += 1

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break

    print(f"\nSession over. You won {wins}/{rounds} round(s). Thanks for playing!")


if __name__ == "__main__":
    main()