import pygame
import random
import argparse

# fonctions
def openfile(file, lenght=None):
    WORDLIST = []
    with open(file, 'r') as file:
        content = file.read()
        newlist = [content.split(",")]
        for worldlist in newlist:
            for word in worldlist:
                if lenght is None or len(word) == lenght + 1:
                    WORDLIST.append(word.strip())
    return WORDLIST

def rdmword(wordlist):
    word = random.choice(wordlist)
    return(word)

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--maxp", default=12, type=int, help="Max penalties allowed")
    parser.add_argument("--lenght", type=int, help="The length of the unknown word")
    parser.add_argument("--time", type=int, help="A time limit")
    return parser.parse_args()

# liste de mots
# word = rdmword(openfile("/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day12/wordlist.txt", 4))
# print(WORDLIST)
# print(rdmword)

# animations pygame
def draw_poteau(screen):
    pygame.draw.line(screen, black, (250, 850), (600, 850), 5)
    pygame.draw.line(screen, black, (300, 200), (300, 850), 5)
    pygame.draw.line(screen, black, (300, 200), (600, 200), 5)
    pygame.draw.line(screen, black, (300, 300), (400, 200), 5)
    pygame.draw.line(screen, black, (600, 200), (600, 300), 5)

def draw_head(screen):
    pygame.draw.circle(screen, black, (600, 330), 30, 3)

def draw_body(screen):
    pygame.draw.line(screen, black, (600, 360), (600, 470), 3)

def draw_leftarm(screen):
    pygame.draw.line(screen, black, (600, 360), (540, 400), 3)

def draw_rightarm(screen):
    pygame.draw.line(screen, black, (600, 360), (660, 400), 3)

def draw_rightleg(screen):
    pygame.draw.line(screen, black, (600, 470), (660, 570), 3)

def draw_leftleg(screen):
    pygame.draw.line(screen, black, (600, 470), (540, 570), 3)

def draw_hangman(screen, numberguess):
    if numberguess >= 0:
        draw_poteau(screen)
    if numberguess >= 1:
        draw_head(screen)
    if numberguess >= 2:
        draw_body(screen)
    if numberguess >= 3:
        draw_leftarm(screen)
    if numberguess >= 4:
        draw_rightarm(screen)
    if numberguess >= 5:
        draw_leftleg(screen)
    if numberguess >= 6:
        draw_rightleg(screen)

# Initialiser pygame
pygame.init()

# Parametre du jeu
width = 1650 #x
height = 1050 #y
black = (0,0,0)

# Initialiser la fenetre
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Hang Man")
bg = pygame.image.load("images/bg.jpg")
bg = pygame.transform.scale(bg, (width, height))
window.blit(bg, (0, 0))

# varuiables et charger fonctions
word = rdmword(openfile("/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day12/wordlist.txt", 5))
correct_guesses = 0
incorrect_guesses = 0
letter_guessed = ''
display_word = "_" * len(word)
print(word)

# Boucle du jeu
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    draw_hangman(window, incorrect_guesses)


    # mettre a jour l'affichage de l'ecran
    pygame.display.flip()

pygame.quit()