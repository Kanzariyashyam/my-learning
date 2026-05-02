import pygame
import sys

pygame.init()

# Screen size
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bounce Box")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Box size
# Note: screen me exact 10x10 cm sab devices par same nahi hota,
# isliye yaha approx size pixels me diya hai.
BOX_SIZE = 120

# Ground position
ground_y = HEIGHT - BOX_SIZE

# Box position
box_x = (WIDTH - BOX_SIZE) // 2
box_y = ground_y

# Physics
velocity_y = 0
gravity = 0.8
jump_strength = -18
is_jumping = False

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Screen me kahin bhi click karne par bounce
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not is_jumping:
                velocity_y = jump_strength
                is_jumping = True

    # Update physics
    if is_jumping:
        box_y += velocity_y
        velocity_y += gravity

        # Top boundary
        if box_y < 0:
            box_y = 0
            velocity_y = 0

        # Bottom boundary
        if box_y >= ground_y:
            box_y = ground_y
            velocity_y = 0
            is_jumping = False

    # Draw
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLACK, (box_x, box_y, BOX_SIZE, BOX_SIZE))

    pygame.display.update()
    clock.tick(60)