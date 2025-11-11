import pygame
import sys

def highscore_screen(screen, clock, highscores):
    font_title = pygame.font.SysFont("comicsansms", 48)
    font_score = pygame.font.SysFont("comicsansms", 32)

    running = True
    while running:
        screen.fill((30, 30, 30))

        # Title
        title_text = font_title.render("Highscores", True, (255, 255, 0))
        title_rect = title_text.get_rect(center=(400, 80))
        screen.blit(title_text, title_rect)

        # Sort highscores descending, show top 5
        top_scores = sorted(highscores, reverse=True)[:5]
        for i, score in enumerate(top_scores, start=1):
            score_text = font_score.render(f"{i}. {score:.2f}s", True, (255, 255, 255))
            score_rect = score_text.get_rect(center=(400, 80 + i * 50))
            screen.blit(score_text, score_rect)

        # Instruction
        instr_text = font_score.render("Click anywhere to return", True, (200, 200, 200))
        instr_rect = instr_text.get_rect(center=(400, 550))
        screen.blit(instr_text, instr_rect)

        pygame.display.flip()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                running = False

        clock.tick(60)
