import random
# Set the secret_number variable here (between 1 and 10)
secret_number = 1

# Initialize the guess variable here with a value of 0
guess = 0
while guess != secret_number:
    guess = random.randint(1, 10)
    print(f"Guessing: {guess}")
print(f"I guessed the right number! It was {secret_number}.")