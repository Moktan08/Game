import pygame
import random

class Background:
    def __init__(self, screen_width, screen_height, ground_y=500, speed=4):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.ground_y = ground_y
        self.speed = speed

        # Ground tile settings
        self.tile_width = 50
        self.tile_height = 20
        self.ground_tiles = []
        for i in range((screen_width // self.tile_width) + 2):
            rect = pygame.Rect(i * self.tile_width, ground_y, self.tile_width, self.tile_height)
            self.ground_tiles.append(rect)

        # Optional obstacles for visual effect
        self.obstacles = []
        self.obstacle_width = 30
        self.obstacle_height = 40
        self.spawn_chance = 0.02  # chance per frame to spawn obstacle

    def update(self):
        # Move ground tiles
        for tile in self.ground_tiles:
            tile.x -= self.speed
        for tile in self.ground_tiles:
            if tile.right < 0:
                tile.x = self.screen_width

        # Spawn obstacles randomly
        if random.random() < self.spawn_chance:
            obs_x = self.screen_width
            obs_y = self.ground_y - self.obstacle_height
            self.obstacles.append(pygame.Rect(obs_x, obs_y, self.obstacle_width, self.obstacle_height))

        # Move obstacles left
        for obs in self.obstacles:
            obs.x -= self.speed
        # Remove obstacles off screen
        self.obstacles = [obs for obs in self.obstacles if obs.right > 0]

    def draw(self, surface):
        # Draw sky
        surface.fill((50, 150, 250))
        # Draw ground
        for tile in self.ground_tiles:
            pygame.draw.rect(surface, (100, 200, 100), tile)
        # Draw obstacles
        for obs in self.obstacles:
            pygame.draw.rect(surface, (200, 50, 50), obs)

    def is_ball_off_screen(self, ball):
        return ball.x + ball.radius < 0 or ball.x - ball.radius > self.screen_width
