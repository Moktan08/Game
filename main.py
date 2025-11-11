import pygame
from ball import Ball
from controls import Controls
from block import Block
from start_screen import start_screen
from game_over import game_over_screen

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Bouncing Ball Adventure")
clock = pygame.time.Clock()
font = pygame.font.SysFont("comicsansms", 28)
highscores = []

start_screen(screen, clock)


# Main Game Loop with Restart
while True:  # loop allows restart
    # Reset game objects
    ball = Ball(x=400, y=100, radius=25, color=(255, 80, 80))
    controls = Controls(ball)
    blocks = []
    block_timer = 0
    block_spawn_interval = 90
    running = True
    start_ticks = pygame.time.get_ticks()  # start timer

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        # Handle input
        controls.handle_input()
        ball.update()

        # Spawn blocks
        block_timer += 1
        if block_timer >= block_spawn_interval:
            block_timer = 0
            blocks.append(Block(800))  # spawn offscreen right

        # Update blocks
        for block in blocks:
            block.update()
            block.collide_with_ball(ball)

        # Remove offscreen blocks
        blocks = [b for b in blocks if b.x + b.width > 0]

        # Timer
        seconds_alive = (pygame.time.get_ticks() - start_ticks) / 1000.0

        # Game Over Check
        if ball.x - ball.radius < 0 or ball.x + ball.radius > 800:
            highscores.append(seconds_alive)  # save this attempt
            try_again = game_over_screen(screen, clock, seconds_alive, highscores)
            running = False
            break

        # Draw everything
        screen.fill((30, 30, 30))
        # Draw floor
        pygame.draw.line(screen, (200, 200, 200), (0, ball.floor_y), (800, ball.floor_y), 2)

        # Draw blocks
        for block in blocks:
            block.draw(screen)

        # Draw ball
        ball.draw(screen, blocks)

        # Draw timer (current survival time)
        time_text = font.render(f"Time: {seconds_alive:.1f}s", True, (255, 255, 255))
        screen.blit(time_text, (10, 10))

        pygame.display.flip()
        clock.tick(60)

    # Quit game if player selected Quit
    if not try_again:
        break

pygame.quit()
