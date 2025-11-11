import pygame

class Controls:
    def __init__(self, ball):
        self.ball = ball
        self.move_speed = 0.6
        self.max_speed = 7
        self.jump_force = -12

        # Jump state
        self.jump_pressed = False
        self.jumps_remaining = 3  # Max 2 jumps (ground + double)

    def handle_input(self):
        keys = pygame.key.get_pressed()

        # Horizontal movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.ball.vel_x -= self.move_speed
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.ball.vel_x += self.move_speed

        # Clamp horizontal speed
        if abs(self.ball.vel_x) > self.max_speed:
            self.ball.vel_x = self.max_speed * (1 if self.ball.vel_x > 0 else -1)

        # Jump input
        jump_key = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
        if jump_key and not self.jump_pressed:
            if self.jumps_remaining > 0:
                self.ball.vel_y = self.jump_force
                self.jumps_remaining -= 1
            self.jump_pressed = True
        elif not jump_key:
            self.jump_pressed = False

        # Reset jumps on ground
        if self.ball.is_on_ground():
            self.jumps_remaining = 3

        # Drop input
        drop_key = keys[pygame.K_DOWN] or keys[pygame.K_s]
        if drop_key:
            self.ball.drop_pressed = True
        else:
            self.ball.drop_pressed = False

