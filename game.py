import pygame
import sys

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Breaker")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED   = (200, 0, 0)
BLUE  = (0, 0, 200)
GREEN = (0, 200, 0)

# Paddle
paddle_width, paddle_height = 100, 15
paddle = pygame.Rect(WIDTH//2 - paddle_width//2, HEIGHT-40, paddle_width, paddle_height)
paddle_speed = 8

# Ball
ball_radius = 10
# Start the ball just above the paddle so it won't immediately fall off-screen
ball = pygame.Rect(WIDTH//2 - ball_radius, HEIGHT-80 - ball_radius, ball_radius*2, ball_radius*2)
# Gentle initial velocity
ball_dx, ball_dy = 3, -3

# Bricks
brick_rows, brick_cols = 5, 8
brick_width = WIDTH // brick_cols
brick_height = 30
bricks = []

for row in range(brick_rows):
    for col in range(brick_cols):
        brick = pygame.Rect(col * brick_width, row * brick_height + 50, brick_width - 5, brick_height - 5)
        bricks.append(brick)

# Game state
clock = pygame.time.Clock()
running = True
playing = True
game_over = False
won = False

def reset_game():
    global paddle, ball, ball_dx, ball_dy, bricks, playing, game_over, won
    paddle = pygame.Rect(WIDTH//2 - paddle_width//2, HEIGHT-40, paddle_width, paddle_height)
    ball.x = WIDTH//2 - ball_radius
    ball.y = HEIGHT-80 - ball_radius
    ball_dx, ball_dy = 3, -3
    bricks = []
    for row in range(brick_rows):
        for col in range(brick_cols):
            brick = pygame.Rect(col * brick_width, row * brick_height + 50, brick_width - 5, brick_height - 5)
            bricks.append(brick)
    playing = True
    game_over = False
    won = False

while running:
    clock.tick(60)  # 60 FPS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if game_over or won:
                    reset_game()
            elif event.key == pygame.K_ESCAPE:
                running = False

    # Key press movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0:
        paddle.x -= paddle_speed
    if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
        paddle.x += paddle_speed

    if playing and not game_over and not won:
        # Move ball
        ball.x += ball_dx
        ball.y += ball_dy

        # Bounce off walls
        if ball.left <= 0 or ball.right >= WIDTH:
            ball_dx = -ball_dx
        if ball.top <= 0:
            ball_dy = -ball_dy
        if ball.bottom >= HEIGHT:
            # Stop the game but keep window open
            game_over = True
            playing = False

        # Ball collision with paddle
        if ball.colliderect(paddle):
            ball_dy = -ball_dy

        # Ball collision with bricks
        hit_index = ball.collidelist(bricks)
        if hit_index != -1:
            bricks.pop(hit_index)
            ball_dy = -ball_dy
            if len(bricks) == 0:
                won = True
                playing = False

    # Draw everything
    screen.fill(BLACK)
    pygame.draw.rect(screen, BLUE, paddle)
    pygame.draw.ellipse(screen, WHITE, ball)
    for brick in bricks:
        pygame.draw.rect(screen, RED, brick)

    # Display messages when game ends
    font = pygame.font.SysFont(None, 36)
    if game_over:
        msg = font.render("Game Over! Press Enter to restart or Esc to quit.", True, WHITE)
        screen.blit(msg, (50, HEIGHT//2 - 20))
    if won:
        msg = font.render("You Won! Press Enter to play again or Esc to quit.", True, WHITE)
        screen.blit(msg, (50, HEIGHT//2 - 20))

    pygame.display.flip()

pygame.quit()
sys.exit()
