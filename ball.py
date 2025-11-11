import pygame

class Ball:
    def __init__(self, x, y, radius=20, color=(255, 0, 0)):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color

        # Physics
        self.vel_x = 0
        self.vel_y = 0
        self.gravity = 0.5
        self.bounce_factor = -0.8
        self.floor_y = 500
        self.ceiling_y = 0
        self.friction = 0.9  # horizontal slowing

        # Jump & drop
        self.drop_pressed = False
        self.jumps_remaining = 2

        # Animation
        self.squash_timer = 0
        self.squash_duration = 8
        self.squash_scale = 1.0

    def update(self):
        # Apply gravity
        self.vel_y += self.gravity
        self.x += self.vel_x
        self.y += self.vel_y

        # Apply horizontal friction if on ground
        if self.is_on_ground() and not self.drop_pressed:
            self.vel_x *= self.friction

        # Floor collision
        if self.y + self.radius > self.floor_y:
            self.y = self.floor_y - self.radius
            if not self.drop_pressed:
                if abs(self.vel_y) > 1:
                    self.vel_y *= self.bounce_factor
                else:
                    self.vel_y = 0
                # Squash/stretch animation
                impact_strength = abs(self.vel_y)
                self.squash_timer = self.squash_duration
                self.squash_scale = 1 + min(impact_strength / 20, 0.6)
            else:
                self.vel_y = 0

        # Ceiling collision
        if self.y - self.radius < self.ceiling_y:
            self.y = self.ceiling_y + self.radius
            if self.vel_y < 0:
                self.vel_y *= self.bounce_factor

        # Squash decay
        if self.squash_timer > 0:
            self.squash_timer -= 1
        else:
            self.squash_scale += (1.0 - self.squash_scale) * 0.2

    def is_on_ground(self):
        return self.y + self.radius >= self.floor_y

    def get_shadow_y(self, blocks):
        shadow_y = self.floor_y
        on_block = False
        min_distance = self.floor_y - (self.y + self.radius)  # distance to floor

        if blocks:
            for block in blocks:
                # Check horizontal overlap
                if self.x + self.radius > block.x and self.x - self.radius < block.x + block.width:
                    # Block is below ball
                    distance_to_block_top = block.y - (self.y + self.radius)
                    if 0 <= distance_to_block_top < min_distance:
                        shadow_y = block.y
                        min_distance = distance_to_block_top
                        on_block = True

        return shadow_y, on_block

    def draw(self, surface, blocks=None):
        # Determine shadow position
        if blocks:
            shadow_y, on_block = self.get_shadow_y(blocks)
        else:
            shadow_y, on_block = self.floor_y, False

        # Distance from ball to surface below
        dist_to_surface = max(1, shadow_y - (self.y + self.radius))
        max_dist = self.floor_y - self.ceiling_y

        # Shadow size shrinks as ball rises
        shadow_scale = 0.4 + 0.6 * max(0, 1 - dist_to_surface / max_dist)

        # Base alpha
        base_alpha = int(60 + 140 * (1 - dist_to_surface / max_dist))

        # Fade shadow if it's on a block
        if on_block:
            base_alpha = int(base_alpha * 0.6)  # reduce opacity

        center_x = int(self.x)
        center_y = shadow_y + 5

        # Draw layered shadow
        max_layers = 5
        for i in range(max_layers):
            layer_scale = shadow_scale * (1 + i * 0.12)
            alpha = max(0, base_alpha - i * 25)
            if alpha <= 0:
                continue

            shadow_width = int(self.radius * layer_scale)
            shadow_height = int(self.radius * 0.25 * layer_scale)
            shadow_surface = pygame.Surface((shadow_width * 2, shadow_height * 2), pygame.SRCALPHA)
            pygame.draw.ellipse(shadow_surface, (0, 0, 0, alpha),
                                (0, 0, shadow_width * 2, shadow_height * 2))
            shadow_rect = shadow_surface.get_rect(center=(center_x, center_y))
            surface.blit(shadow_surface, shadow_rect)

        # Draw ball with squash/stretch
        width = int(self.radius * self.squash_scale)
        height = int(self.radius / self.squash_scale)
        ellipse_rect = pygame.Rect(0, 0, width * 2, height * 2)
        ellipse_rect.center = (int(self.x), int(self.y))
        pygame.draw.ellipse(surface, self.color, ellipse_rect)
