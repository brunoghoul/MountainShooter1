import pygame

pygame.init()

window = pygame.display.set_mode((600, 480))
pygame.display.set_caption("Mountain Shooter")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()