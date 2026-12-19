# src/player.py
import pygame
from src.settings import PLAYER_SPEED, PLAYER_RADIUS, PLAYER_COLOR, PLAYER_OUTLINE

class Player:
    def __init__(self, x, y):
        # Use a 2D vector to store the player's actual coordinates in the "world map"
        self.pos = pygame.math.Vector2(x, y)
        self.direction = pygame.math.Vector2(0, 0)
        self.speed = PLAYER_SPEED
        self.radius = PLAYER_RADIUS

    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = 0
        self.direction.y = 0

        # Support both WASD and arrow keys
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.direction.y -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.direction.y += 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.direction.x -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.direction.x += 1

        # Prevent faster diagonal movement: scale the vector length to 1
        if self.direction.length() > 0:
            self.direction = self.direction.normalize()

    def update(self, dt):
        self.handle_input()
        self.pos += self.direction * self.speed * dt

    def draw(self, surface, camera_offset):
        # Screen draw position = world coordinates - camera offset
        screen_pos = self.pos - camera_offset
        center = (int(screen_pos.x), int(screen_pos.y))
        pygame.draw.circle(surface, PLAYER_COLOR, center, self.radius)
        pygame.draw.circle(surface, PLAYER_OUTLINE, center, self.radius, 3)