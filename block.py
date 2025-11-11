import pygame
import random

class Block:
    def __init__(self, x, width=120, min_height=50, max_height=300, color=(100, 200, 100), floor_y=500):
        """
        width: 120 (larger obstacles)
        Blocks spawn entirely above floor
        """
        self.x = x
        self.width = width
        self.color = color

        # Ensure block spawns above floor
        max_spawn_y = floor_y - min_height
        self.height = random.randint(min_height, max_height)
        self.y = random.randint(0, max_spawn_y - self.height)

        self.vel_x = -4  # blocks move left

    def update(self):
        self.x += self.vel_x

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))

    def collide_with_ball(self, ball):
        ball_rect = pygame.Rect(ball.x - ball.radius, ball.y - ball.radius,
                                ball.radius * 2, ball.radius * 2)
        block_rect = pygame.Rect(self.x, self.y, self.width, self.height)

        if not ball_rect.colliderect(block_rect):
            return  # no collision

        # Centers for overlap calculation
        dx_center = (ball.x) - (self.x + self.width / 2)
        dy_center = (ball.y) - (self.y + self.height / 2)

        overlap_x = (self.width / 2 + ball.radius) - abs(dx_center)
        overlap_y = (self.height / 2 + ball.radius) - abs(dy_center)

        if overlap_x < overlap_y:
            # Horizontal collision
            if dx_center > 0:
                # Ball hits block from right
                ball.x = self.x + self.width + ball.radius
            else:
                # Ball hits block from left
                ball.x = self.x - ball.radius

            ball.vel_x *= -0.8  # reduce horizontal velocity
        else:
            # Vertical collision
            if dy_center > 0:
                # Ball hit block from below
                if ball.vel_y < 0:  # only if moving upward
                    ball.y = self.y + self.height + ball.radius
                    ball.vel_y = 0
            else:
                # Ball landed on top of block
                if ball.vel_y > 0:  # only if moving downward
                    ball.y = self.y - ball.radius

                    if not ball.drop_pressed:
                        # Bounce only if velocity significant
                        ball.vel_y *= -0.8 if abs(ball.vel_y) > 1 else 0
                    else:
                        # Drop key pressed: no bounce
                        ball.vel_y = 0

                    # Reset jumps when landing
                    ball.jumps_remaining = 3

            # Squash/stretch animation
            impact_strength = abs(ball.vel_y)
            ball.squash_timer = ball.squash_duration
            ball.squash_scale = 1 + min(impact_strength / 20, 0.6)
