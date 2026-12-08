import random
import string
from collections import Counter


def play_game():
    best_score = 0

    while True:
        secret_number = random.randint(1, 100)
        max_attempts = 7
        attempts = 0
        score = 100

        print("\\n--- NUMBER GUESSING GAME ---")
        print("I have selected a number between 1 and 100.")
        print(f"You have {max_attempts} attempts.")

        while attempts < max_attempts:
            user_input = input("Enter your guess: ").strip()

            if not user_input.isdigit():
                print("Please enter a valid whole number.")
                continue

            guess = int(user_input)
            if not 1 <= guess <= 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("Correct! You guessed the number.")
                print(f"Attempts used: {attempts}")
                print(f"Your score: {score}")
                best_score = max(best_score, score)
                break
            elif guess < secret_number:
                print("Too low!")
            else:
                print("Too high!")

            score = max(0, score - 10)
            print(f"Attempts left: {max_attempts - attempts}")
        else:
            print(f"Game over! The number was {secret_number}.")
            print("Your score: 0")

        print(f"Best score: {best_score}")
        if input("Play again? (y/n): ").strip().lower() != "y":
            break


def count_words(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None

    text = text.translate(str.maketrans("", "", string.punctuation))
    return Counter(text.split())


def run_word_counter():
    print("\\n--- WORD COUNTER ---")
    path = input("Enter text file name (default: sample.txt): ").strip()
    if not path:
        path = "sample.txt"

    counts = count_words(path)
    if counts is None:
        return

    print(f"Total words:  {sum(counts.values())}")
    print(f"Unique words: {len(counts)}")
    print("\\nTop 10 most common words:")
    print(f"{'Word':<20}{'Count':>8}")
    print("-" * 28)
    for word, frequency in counts.most_common(10):
        print(f"{word:<20}{frequency:>8}")


def main():
    while True:
        print("\\n===== NUMBER GUESSING GAME & WORD COUNTER =====")
        print("1. Play the number guessing game")
        print("2. Count words in a text file")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            play_game()
        elif choice == "2":
            run_word_counter()
        elif choice == "3":
            print("Thank you for using this program!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
