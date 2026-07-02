import math
from src.settings import *

class Map:
    def __init__(self):
        # Simplified Dust2 layout
        self.text_map = [
            'WWWWWWWWWWWWWWWWWWWWWWWW',
            'W..........W...........W',
            'W..........W...........W',
            'W....WWWW..W....WWWW...W',
            'W....W.........W.......W',
            'W....W.........W.......W',
            'W....W.........W.......W',
            'W....WWWW......WWWW....W',
            'W......................W',
            'W......................W',
            'WWWWWWWW.......WWWWWWWWW',
            'W......................W',
            'W......................W',
            'W....WWWW......WWWW....W',
            'W....W.........W.......W',
            'W....W.........W.......W',
            'W....W.........W.......W',
            'W....WWWW......WWWW....W',
            'W......................W',
            'W......................W',
            'WWWWWWWWWWWWWWWWWWWWWWWW',
        ]
        self.world_map = {}
        self.rows = len(self.text_map)
        self.cols = len(self.text_map[0])
        for j, row in enumerate(self.text_map):
            for i, char in enumerate(row):
                if char == 'W':
                    self.world_map[(i * TILE, j * TILE)] = 'W'

class Player:
    def __init__(self):
        self.x, self.y = PLAYER_POS
        self.angle = PLAYER_ANGLE
        self.health = 100
        self.weapon = 0  # 0, 1, 2
        self.weapons = ['Knife', 'Pistol', 'Rifle']

    @property
    def pos(self):
        return (self.x, self.y)

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def rotate(self, d_angle):
        self.angle += d_angle
        self.angle %= math.tau

def mapping(a, b):
    return (a // TILE) * TILE, (b // TILE) * TILE

def ray_casting(player_pos, player_angle, world_map):
    ray_casting_result = []
    ox, oy = player_pos
    xm, ym = mapping(ox, oy)
    cur_angle = player_angle - HALF_FOV
    for ray in range(NUM_RAYS):
        sin_a = math.sin(cur_angle)
        cos_a = math.cos(cur_angle)
        sin_a = sin_a if sin_a else 0.000001
        cos_a = cos_a if cos_a else 0.000001

        # verticals
        x, dx = (xm + TILE, 1) if cos_a >= 0 else (xm, -1)
        for i in range(0, WIDTH, TILE):
            depth_v = (x - ox) / cos_a
            yv = oy + depth_v * sin_a
            if mapping(x + dx, yv) in world_map:
                break
            x += dx * TILE

        # horizontals
        y, dy = (ym + TILE, 1) if sin_a >= 0 else (ym, -1)
        for i in range(0, HEIGHT, TILE):
            depth_h = (y - oy) / sin_a
            xh = ox + depth_h * cos_a
            if mapping(xh, y + dy) in world_map:
                break
            y += dy * TILE

        # projection
        if depth_v < depth_h:
            depth = depth_v
            offset = yv % TILE
        else:
            depth = depth_h
            offset = xh % TILE

        depth *= math.cos(player_angle - cur_angle)
        depth = max(depth, 0.00001)
        proj_height = min(int(PROJ_COEFF / depth), HEIGHT * 2)

        ray_casting_result.append((depth, proj_height, offset))
        cur_angle += DELTA_ANGLE
    return ray_casting_result
