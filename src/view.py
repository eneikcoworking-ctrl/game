import pygame
from src.settings import *

class View:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont('Arial', 36, bold=True)
        self.wall_texture = self.load_texture('assets/textures/wall.png', (TILE, TILE))
        self.weapon_textures = [
            self.load_texture(f'assets/textures/weapon_{i}.png', (400, 400))
            for i in range(3)
        ]

    def load_texture(self, path, res):
        try:
            texture = pygame.image.load(path).convert_alpha()
            return pygame.transform.scale(texture, res)
        except (pygame.error, FileNotFoundError):
            # Fallback texture: a colored square
            surf = pygame.Surface(res)
            surf.fill((100, 100, 100))
            pygame.draw.rect(surf, (200, 200, 200), (0, 0, res[0], res[1]), 5)
            return surf

    def draw_background(self):
        # Sky
        pygame.draw.rect(self.screen, BLUE, (0, 0, WIDTH, HEIGHT // 2))
        # Floor
        pygame.draw.rect(self.screen, GRAY, (0, HEIGHT // 2, WIDTH, HEIGHT // 2))

    def draw_world(self, ray_casting_result):
        for ray, values in enumerate(ray_casting_result):
            depth, proj_height, offset = values

            # Simple texture mapping (column by column)
            wall_column = self.wall_texture.subsurface(int(offset), 0, 1, TILE)
            wall_column = pygame.transform.scale(wall_column, (SCALE, proj_height))

            # Shading
            color = 255 / (1 + depth * depth * 0.00001)
            wall_column.fill((color, color, color), special_flags=pygame.BLEND_RGB_MULT)

            self.screen.blit(wall_column, (ray * SCALE, HEIGHT // 2 - proj_height // 2))

    def draw_hud(self, player):
        # Weapon sprite
        weapon_sprite = self.weapon_textures[player.weapon]
        self.screen.blit(weapon_sprite, (WIDTH // 2 - 200, HEIGHT - 400))

        # Health
        health_text = self.font.render(f'HEALTH: {player.health}', True, RED)
        self.screen.blit(health_text, (20, HEIGHT - 50))
        # Weapon
        weapon_text = self.font.render(f'WEAPON: {player.weapons[player.weapon]}', True, YELLOW)
        self.screen.blit(weapon_text, (WIDTH - 250, HEIGHT - 50))

    def draw_mini_map(self, player, world_map):
        mini_map_scale = 5
        for x, y in world_map:
            pygame.draw.rect(self.screen, WHITE, (x // mini_map_scale, y // mini_map_scale,
                                                 TILE // mini_map_scale, TILE // mini_map_scale), 1)

        pygame.draw.circle(self.screen, GREEN, (int(player.x // mini_map_scale), int(player.y // mini_map_scale)), 5)
        # Direction line
        pygame.draw.line(self.screen, GREEN, (player.x // mini_map_scale, player.y // mini_map_scale),
                         (player.x // mini_map_scale + 10 * math.cos(player.angle),
                          player.y // mini_map_scale + 10 * math.sin(player.angle)), 2)

    def render(self, player, world_map, ray_casting_result):
        self.draw_background()
        self.draw_world(ray_casting_result)
        self.draw_hud(player)
        self.draw_mini_map(player, world_map)
