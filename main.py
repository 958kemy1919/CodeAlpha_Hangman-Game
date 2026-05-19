from random import choice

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
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

words = ["Desert","Mexico City","Intelligence Service","New York","Chocolate egg","Minecraft game"]

print("Welcome to the Hangman Game")
print("You have 6 lives to guess the word")
play = input("Are you ready to play? Enter 'y' to play: ").lower()
num_of_guesses = 0
wrong_guesses = 0
random_word = ""
is_game_on = False
if play == "y":
    random_word = choice(words)
    is_game_on = True

word = []
my_word = []
my_guesses = []
score = 0
for letter in random_word:
    word.append(letter)
    if letter == " ":
        my_word.append(" ")
    else:
        my_word.append("_")
print(word)
while is_game_on:
    if "_" not in my_word:
        print(f"BRAVO! You guess the word {random_word}! You had {num_of_guesses} attempts")
        is_game_on = False
    else:
        print(HANGMANPICS[wrong_guesses])
        print("The word to guess: ")
        [print(l, end=" ") for l in my_word]
        print("\n")
        your_letter = input("Enter your letter: ").lower()
        num_of_guesses+=1
        count = 0

        if your_letter in my_guesses:
            print("You've already tried that letter.")
            num_of_guesses-=1
        else:
            for i in range(0,len(word)):
                if your_letter == word[i].lower() and "_" in my_word:
                    print(f"Letter {your_letter} is in the word. Wrong attempts: {wrong_guesses}")
                    my_word[i] = word[i]
                    count+=1
                    my_guesses.append(your_letter)
            if count == 0:
                wrong_guesses+=1
                print(f"Letter {your_letter} not in the word. You've lost life! Wrong attempts: {wrong_guesses}")
                if your_letter not in my_word:
                    my_guesses.append(your_letter)
                if wrong_guesses>=6:
                    is_game_on=False
                    print(HANGMANPICS[wrong_guesses])
                    print(f"GAME OVER! You've lost all your lives! The word was {random_word}")
