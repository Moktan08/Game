import pygame
import sys
import math

def start_screen(screen, clock):
    try:
        title_font = pygame.font.Font("Pacifico.ttf", 64)
    except:
        title_font = pygame.font.SysFont("comicsansms", 64)
    click_font = pygame.font.SysFont("comicsansms", 32)

    running = True
    while running:
        screen.fill((30, 30, 30))

        # Title
        title_text = title_font.render("Bouncing Ball Adventure", True, (255, 200, 100))
        title_rect = title_text.get_rect(center=(400, 200))
        screen.blit(title_text, title_rect)

        # Click to start text with floating effect
        click_text = click_font.render("Click anywhere to start", True, (200, 200, 200))
        offset = int(5 * math.sin(pygame.time.get_ticks() * 0.005))
        click_rect = click_text.get_rect(center=(400, 400 + offset))
        screen.blit(click_text, click_rect)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                running = False

        clock.tick(60)
