import random

def choose_difficulty():
    print("\nSelect Difficulty Level")
    print("1. Easy (1 - 10)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 200)")

    while True:
        choice = input("Choose 1, 2, or 3: ")

        if choice == "1":
            return 10
        if choice == "2":
            return 50
        if choice == "3":
            return 200
        else:
            print("Invalid choice. Please try again.")

def play_game(best_score):
    max_number = choose_difficulty()
    secret_number = random.randint(1, max_number)
    attempts = 0

    print(f"\nI have selected a number between 1 and {max_number}")
    print("Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Correct! You guessed the number in {attempts} attempts.")

            if best_score is None or attempts < best_score:
                best_score = attempts
                print("New best score!")

            break
    return best_score

def main():
    best_score = None
    
    print("Welcome to the number guessing game!")

    while True:
        best_score = play_game(best_score)

        print("\nMenu")
        print("1. Play Again")
        print("2. Exit")

        choice = input("Choose an option: ")

        if choice != "1":
            print("Thanks for playing! Goodbye.")
            break

        if best_score is not None:
            print(f"Best Score so far: {best_score} attempts")

if __name__ =="__main__":
    main()