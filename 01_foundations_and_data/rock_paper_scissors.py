import random

CHOICES = {1: "Rock", 2: "Paper", 3: "Scissors"}

def print_game_rules():
    rules = """
    ==================================================
        🎮 WELCOME TO ROCK, PAPER, SCISSORS        
    ==================================================
    [ GESTURES & HAND SIGNS ]
    • ✊ Rock     (Closed fist)
    • ✋ Paper    (Flat palm facing down)
    • ✌️ Scissors (Extended index & middle fingers)
    Rules: ✊ Beats ✌️ | ✌️ Beats ✋ | ✋ Beats ✊ | Same choice = 🤝 Tie!\n
    """
    print(rules)

def get_user_choice():
    while True:
        user_input = input(
            "Enter a number between 1 and 3 to choose your gesture:\n"
            "1. Rock\n2. Paper\n3. Scissors\nYour choice: "
        )
        try:
            user_value = int(user_input)
        except ValueError:
            print("Invalid input. Please enter 1, 2, or 3.")
            continue

        if user_value in CHOICES:
            return user_value

        print("Invalid choice. Please choose a number between 1 and 3.")

def get_computer_choice():
    return random.choice(list(CHOICES.keys()))

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == 1 and computer == 3) or (user == 2 and computer == 1) or (user == 3 and computer == 2):
        return "You win!"
    else:
        return "Computer wins!"

def display_result(user, computer, result):
    print(f"\nYou chose: {CHOICES[user]}")
    print(f"Computer chose: {CHOICES[computer]}")
    print(result)

def main():
    print_game_rules()
    user_choice = get_user_choice()
    computer_choice = get_computer_choice()
    result = determine_winner(user_choice, computer_choice)
    display_result(user_choice, computer_choice, result)

if __name__ == "__main__":
    main()