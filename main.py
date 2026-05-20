from random import choice

# Hangman stages (drawing changes after every wrong guess)
HANGMANPICS = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========''']

# List of predefined words
words = [
    "Desert",
    "Mexico City",
    "Intelligence Service",
    "New York",
    "Chocolate Egg",
    "Minecraft Game"
]

print("=== WELCOME TO HANGMAN ===")
print("You have 6 lives to guess the word.")

# Ask player if they want to play
play = input("Enter 'y' to start the game: ").lower()

# Game variables
wrong_guesses = 0
num_of_guesses = 0
used_letters = []

if play == "y":

    # Randomly choose a word
    random_word = choice(words)

    # Convert word into a list
    word = list(random_word)

    # Create hidden version of the word
    hidden_word = []

    for letter in word:
        if letter == " ":
            hidden_word.append(" ")
        else:
            hidden_word.append("_")

    # Main game loop
    while True:

        # Display current hangman stage
        print(HANGMANPICS[wrong_guesses])

        # Show current progress
        print("\nWord:")
        print(" ".join(hidden_word))

        # Check if player won
        if "_" not in hidden_word:
            print(f"\nCONGRATULATIONS! You guessed the word: {random_word}")
            print(f"Total attempts: {num_of_guesses}")
            break

        # Ask player for a letter
        guess = input("\nEnter a letter: ").lower()
        # Check if user entered exactly one character
        if len(guess) != 1:
            print("Please enter ONLY one character!")
            continue
        num_of_guesses += 1

        # Prevent duplicate guesses
        if guess in used_letters:
            print("You already tried that letter.")
            num_of_guesses -= 1
            continue

        # Save guessed letter
        used_letters.append(guess)

        # Track if guess was correct
        correct_guess = False

        # Reveal matching letters
        for i in range(len(word)):
            if guess == word[i].lower():
                hidden_word[i] = word[i]
                correct_guess = True

        # If guess was wrong
        if not correct_guess:
            wrong_guesses += 1
            print(f"Wrong guess! Lives left: {6 - wrong_guesses}")

        # Check if player lost
        if wrong_guesses >= 6:
            print(HANGMANPICS[wrong_guesses])
            print(f"\nGAME OVER! The word was: {random_word}")
            break

else:
    print("Maybe next time!")
