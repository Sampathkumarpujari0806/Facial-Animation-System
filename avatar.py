

import pygame
import os

# Initialize Pygame
pygame.init()

# Window settings
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Custom 2D Avatar")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Asset folder
ASSET_FOLDER = "assets"

# Load avatar images
avatar_images = {
    "neutral": pygame.image.load(
        os.path.join(ASSET_FOLDER, "neutral.png")
    ).convert_alpha(),

    "blink": pygame.image.load(
        os.path.join(ASSET_FOLDER, "blink.png")
    ).convert_alpha(),

    "smile": pygame.image.load(
        os.path.join(ASSET_FOLDER, "smile.png")
    ).convert_alpha(),

    "mouth_open": pygame.image.load(
        os.path.join(ASSET_FOLDER, "mouth_open.png")
    ).convert_alpha(),

    "eyebrows_up": pygame.image.load(
        os.path.join(ASSET_FOLDER, "eyebrows_up.png")
    ).convert_alpha()
}

# Resize images
AVATAR_SIZE = (400, 400)

for name in avatar_images:
    avatar_images[name] = pygame.transform.smoothscale(
        avatar_images[name],
        AVATAR_SIZE
    )

# Default expression
current_expression = "neutral"

# Font
font = pygame.font.Font(None, 32)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Keyboard controls
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                current_expression = "neutral"

            elif event.key == pygame.K_2:
                current_expression = "blink"

            elif event.key == pygame.K_3:
                current_expression = "smile"

            elif event.key == pygame.K_4:
                current_expression = "mouth_open"

            elif event.key == pygame.K_5:
                current_expression = "eyebrows_up"

    # Background
    screen.fill(WHITE)

    # Display avatar
    avatar = avatar_images[current_expression]

    avatar_rect = avatar.get_rect(center=(WIDTH // 2, HEIGHT // 2))

    screen.blit(avatar, avatar_rect)

    # Display expression name
    text = font.render(
        f"Expression: {current_expression}",
        True,
        BLACK
    )

    screen.blit(text, (20, 20))

    # Keyboard instructions
    instructions = font.render(
        "1: Neutral  2: Blink  3: Smile  4: Mouth  5: Eyebrows",
        True,
        BLACK
    )

    screen.blit(instructions, (20, HEIGHT - 40))

    pygame.display.update()

    clock.tick(30)

pygame.quit()
