import pygame
import sys
from highscore_screen import highscore_screen

def game_over_screen(screen, clock, time_survived, highscores):
    """
    Game Over screen with:
    - Try Again
    - View Highscores
    - Quit
    """
    font_large = pygame.font.SysFont("comicsansms", 64)
    font_button = pygame.font.SysFont("comicsansms", 36)

    title_text = font_large.render("Game Over!", True, (255, 50, 50))
    title_rect = title_text.get_rect(center=(400, 150))

    # Buttons
    try_text = font_button.render("Try Again", True, (255, 255, 255))
    scores_text = font_button.render("View Highscores", True, (255, 255, 255))
    quit_text = font_button.render("Quit", True, (255, 255, 255))

    try_rect = try_text.get_rect(center=(400, 300))
    scores_rect = scores_text.get_rect(center=(400, 380))
    quit_rect = quit_text.get_rect(center=(400, 460))

    running = True
    choice = False  # Try Again

    while running:
        screen.fill((30, 30, 30))
        screen.blit(title_text, title_rect)
        mouse_pos = pygame.mouse.get_pos()

        # Hover effect
        if try_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (100, 100, 255), try_rect.inflate(20, 10))
        if scores_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (100, 255, 100), scores_rect.inflate(20, 10))
        if quit_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (255, 100, 100), quit_rect.inflate(20, 10))

        screen.blit(try_text, try_rect)
        screen.blit(scores_text, scores_rect)
        screen.blit(quit_text, quit_rect)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if try_rect.collidepoint(event.pos):
                    choice = True
                    running = False
                elif scores_rect.collidepoint(event.pos):
                    highscore_screen(screen, clock, highscores)
                elif quit_rect.collidepoint(event.pos):
                    choice = False
                    running = False

    return choice
