Guess the number:

import random
# Generate a random number between 1 and 10
number = random.randint(1, 10)

while True:
# Get the users guess as an integer
    guess = int(input("Guess a number between 1 and 10: "))
# check if guess is correct
    if guess == number:
        print("Correct! You guessed the number.")
        break   # Exit the loop if correct number is guessed

# check if the guess is lower than the number
    elif guess < number:
        print("Too low!")
# If the guess is higher than the number
    else:
        print("Too high!")


Word scramble:

# Import the random module
import random

# List of words for the game
words = ["Java", "python", "Javascript", "automation", "pytest", "guvi", "selenium"]

# Choose a random word from the list
word = random.choice(words)

# Scramble the selected word
scrambled = "".join(random.sample(word, len(word)))

# Display the scrambled word to the user
print("Guess the correct word:")
print("Scrambled word:", scrambled)

# Keep asking the user until the correct word is guessed
while True:

    # Get the user's guess
    guess = input("Enter your answer: ")

    # Check if the guess matches the original word
    if guess.lower() == word.lower():
        print("Correct! You guessed the word.")
        break  # Exit the loop when the answer is correct

    # If the guess is incorrect, ask the user to try again
    else:
        print("Wrong answer. Try again!")

