from english_words import english_words_lower_set
from collections import Counter
import random

def loose(n):
    if n >= 12:
        print("You loose!")

def rdm():
    set = {1, 2, 3, 4, 5, 6}
    return random.choice(list(set))

def eng_set():
    mot = random.choice(list(english_words_lower_set))
    return mot

def brick(s):
    brick = "_"
    for i in range(len(s) - 1):
        brick += " _"
    return brick

# loose(12)
# print(rdm())
# print(eng_set())
# print(brick(eng_set()))

word = eng_set()
print(word)
correct_guesses = 0
incorrect_guesses = 0
letter_guessed = ''

while incorrect_guesses < 12 and correct_guesses < len(word):

    print(brick(word))
    letter_guess = input("Try to guess: ").lower()

    if len(letter_guess) == 1:
        if letter_guess in word:
            correct_guesses += 1
            print(f"Found one {letter_guess.capitalize()}")
            



        else:
            incorrect_guesses += 1
            print(f"No {letter_guess.capitalize()} found")
    
    elif len(letter_guess) == len(word):
        if letter_guess == word:
            print("Word discoverd gg!")
        else:
            print(f"{letter_guess.upper()}: incorrect guess")
            incorrect_guesses += 5

    elif letter_guess in letter_guessed:
        print("You have already discovered this leter")
        continue

    else:
        print("please enter full word or number 1 by 1")