import pygame

def draw_stickman(screen):

    black = (0, 0, 0)
    # tete et corps
    pygame.draw.circle(screen, black, (300, 150), 30, 3)
    pygame.draw.line(screen, black, (300, 180), (300, 300), 3)
    # bras
    pygame.draw.line(screen, black, (300, 200), (250, 250), 3)
    pygame.draw.line(screen, black, (300, 200), (350, 250), 3)
    # jambes
    pygame.draw.line(screen, black, (300, 300), (250, 380), 3)
    pygame.draw.line(screen, black, (300, 300), (350, 380), 3)

pygame.init()

width = 600
height = 600

window = pygame.display.set_mode((width, height))
bg = pygame.image.load("hangman/images/bg.jpg")
bg = pygame.transform.scale(bg, (width, height))

window.blit(bg, (0, 0))
draw_stickman(window)
pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()