from english_words import english_words_lower_set
import random
import argparse
import time
import threading
import os

parser = argparse.ArgumentParser()
parser.add_argument("--maxp", default=12, type=int, help="Max penalties allowed")
parser.add_argument("--lenght", type=int, help="The length of the unknown word")
parser.add_argument("--time", type=int, help="A time limit")
args = parser.parse_args()
# print(args.maxp)
# print(args.lenght)
# print(args.time)

def loose(n):
    if n >= args.maxp:
        print(f"-> Max attemps reached ({args.maxp}), You lost!")
        print("")
        print(f"-> The word was '{word.capitalize()}'")

def rdm():
    set = {1, 2, 3, 4, 5, 6}
    return random.choice(list(set))

def eng_set(lenght=None):
    if lenght:
        mot_possibles = [mot for mot in english_words_lower_set if len(mot) == lenght]
        mot = random.choice(mot_possibles)
    else:
        mot = random.choice(list(english_words_lower_set))
    
    return mot

def brick(s):
    brick = "_"
    for i in range(len(s) - 1):
        brick += " _"
    return brick

def start_timer(s):
    def countdown():
        time.sleep(s)
        print(f"-> No time left, you lost ! The word was '{word.capitalize()}'")
        os._exit(0)
    t = threading.Thread(target=countdown, daemon=True)
    t.start()

# loose(12)
# print(rdm())
# print(eng_set())
# print(brick(eng_set()))

word = eng_set(args.lenght)
# print(word)
correct_guesses = 0
incorrect_guesses = 0
letter_guessed = ''
display_word = "_" * len(word)
# print(brick(word))

if args.time:
    start_timer(args.time)
    print(f"[Time limit of {args.time}s started!]\n")

while incorrect_guesses < args.maxp and "_" in display_word:
    # print("\n====================\n")
    print("->", " ".join(display_word), f"/ Penalities {incorrect_guesses}/{args.maxp}")
    print("\n====================\n")

    letter_guess = input("Guess > ").lower()
    print("")

    if letter_guess in letter_guessed:
        print("!> You have already discovered this leter")
        continue

    elif len(letter_guess) == 1:
        if letter_guess not in letter_guessed:
            if letter_guess in word:
                correct_guesses += 1
                letter_guessed += letter_guess
                print(f"-> Found one '{letter_guess.capitalize()}'")
                new_brick = ""
                for i in range(len(word)):
                    if word[i] == letter_guess:
                        new_brick += letter_guess
                    else:
                        if i < len(display_word):
                            new_brick += display_word[i]
                        else:
                            new_brick += "_"
                display_word = new_brick
                if "_" not in display_word:
                    print("")
                    print("->", " ".join(display_word), f"/ Penalities {incorrect_guesses}/{args.maxp}")
                    print("-> Word discoverd gg!")
                    break
                # print(" ".join(display_word), f"/ {incorrect_guesses} penalty")
            

            else:
                incorrect_guesses += 1
                print(f"-> No '{letter_guess.capitalize()}' found")
                # print(" ".join(display_word), f"/ {incorrect_guesses} penalty")
                loose(incorrect_guesses)
    
    elif len(letter_guess) == len(word):
        if letter_guess == word:
            print("-> Word discoverd gg!")
            break
        else:
            print(f"-> {letter_guess.upper()}: incorrect guess")
            incorrect_guesses += 5
            # print(" ".join(display_word), f"/ {incorrect_guesses} penalty")
            
            if loose(incorrect_guesses):
                print("")
                print(f"-> The word was '{word.capitalize()}'")

    else:
        print("!> Please enter full word or number 1 by 1")
        continue