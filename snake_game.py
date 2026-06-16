import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Snake settings
BLOCK_SIZE = 20
SNAKE_SPEED = 10

# Font
font = pygame.font.SysFont("Arial", 30)

clock = pygame.time.Clock()


def draw_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    SCREEN.blit(text, (10, 10))


def draw_snake(snake_list):
    for block in snake_list:
        pygame.draw.rect(
            SCREEN,
            GREEN,
            [block[0], block[1], BLOCK_SIZE, BLOCK_SIZE]
        )


def game():
    x = WIDTH // 2
    y = HEIGHT // 2

    x_change = BLOCK_SIZE
    y_change = 0

    snake = [
        [x, y],
        [x - BLOCK_SIZE, y],
        [x - (2 * BLOCK_SIZE), y]
    ]

    food_x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
    food_y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)

    score = 0

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -BLOCK_SIZE
                    y_change = 0

                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = BLOCK_SIZE
                    y_change = 0

                elif event.key == pygame.K_UP and y_change == 0:
                    x_change = 0
                    y_change = -BLOCK_SIZE

                elif event.key == pygame.K_DOWN and y_change == 0:
                    x_change = 0
                    y_change = BLOCK_SIZE

        x += x_change
        y += y_change

        # Wall collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            running = False

        snake.insert(0, [x, y])

        # Food collision
        if x == food_x and y == food_y:
            score += 1
            food_x = random.randrange(
                0,
                WIDTH - BLOCK_SIZE,
                BLOCK_SIZE
            )
            food_y = random.randrange(
                0,
                HEIGHT - BLOCK_SIZE,
                BLOCK_SIZE
            )
        else:
            snake.pop()

        # Self collision
        if [x, y] in snake[1:]:
            running = False

        SCREEN.fill(BLACK)

        pygame.draw.rect(
            SCREEN,
            RED,
            [food_x, food_y, BLOCK_SIZE, BLOCK_SIZE]
        )

        draw_snake(snake)
        draw_score(score)

        pygame.display.update()
        clock.tick(SNAKE_SPEED)

    pygame.quit()


game()