import pygame
import math
from src.settings import *
from src.model import ray_casting

class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.clock = pygame.time.Clock()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    self.model.weapon = 0
                elif event.key == pygame.K_2:
                    self.model.weapon = 1
                elif event.key == pygame.K_3:
                    self.model.weapon = 2
        return True

    def handle_input(self):
        keys = pygame.key.get_pressed()
        sin_a = math.sin(self.model.angle)
        cos_a = math.cos(self.model.angle)

        dx, dy = 0, 0
        speed = PLAYER_SPEED

        if keys[pygame.K_w]:
            dx += speed * cos_a
            dy += speed * sin_a
        if keys[pygame.K_s]:
            dx -= speed * cos_a
            dy -= speed * sin_a
        if keys[pygame.K_a]:
            dx += speed * sin_a
            dy -= speed * cos_a
        if keys[pygame.K_d]:
            dx -= speed * sin_a
            dy += speed * cos_a

        # Simple collision detection
        new_x = self.model.x + dx
        new_y = self.model.y + dy

        # Check if new position is within a wall
        # We need a more robust collision detection for a real game,
        # but for a prototype, this will do if we check the map grid.
        if (int(new_x // TILE) * TILE, int(self.model.y // TILE) * TILE) not in self.model.world_map:
            self.model.x = new_x
        if (int(self.model.x // TILE) * TILE, int(new_y // TILE) * TILE) not in self.model.world_map:
            self.model.y = new_y

        if keys[pygame.K_LEFT]:
            self.model.rotate(-0.05)
        if keys[pygame.K_RIGHT]:
            self.model.rotate(0.05)

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.handle_input()

            # Update
            ray_casting_result = ray_casting(self.model.pos, self.model.angle, self.model.world_map)

            # Draw
            self.view.render(self.model, self.model.world_map, ray_casting_result)

            pygame.display.flip()
            self.clock.tick(FPS)
