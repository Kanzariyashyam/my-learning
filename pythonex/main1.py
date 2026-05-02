import pygame
import sys
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Bounce Box")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Box size
BOX_SIZE = 100   # approx square

# Starting position
x = WIDTH // 2 - BOX_SIZE // 2
y = HEIGHT // 2 - BOX_SIZE // 2

# Speed
dx = 5
dy = 4

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Mouse click par new random direction
        if event.type == pygame.MOUSEBUTTONDOWN:
            dx = random.choice([-8, -7, -6, 6, 7, 8])
            dy = random.choice([-8, -7, -6, 6, 7, 8])

    # Move box
    x += dx
    y += dy

    # Left-right wall collision
    if x <= 0:
        x = 0
        dx = -dx
    elif x + BOX_SIZE >= WIDTH:
        x = WIDTH - BOX_SIZE
        dx = -dx

    # Top-bottom wall collision
    if y <= 0:
        y = 0
        dy = -dy
    elif y + BOX_SIZE >= HEIGHT:
        y = HEIGHT - BOX_SIZE
        dy = -dy

    # Draw
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLACK, (x, y, BOX_SIZE, BOX_SIZE))

    pygame.display.update()
    clock.tick(60)