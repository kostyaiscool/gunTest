from typing import Tuple

import pygame as pg


class Wall(pg.sprite.Sprite):
    def __init__(self, x, y, width, height, color):
        super().__init__()
        self.image = pg.Surface((width, height), pg.SRCALPHA)
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))
        # self.rect = pg.Rect(x, y, width, height)
        # self.rect.
        self.x = x
        self.y = y

    def is_touching(self, other):
        return self.rect.colliderect(other.rect)

    def touches_any(self, group):
        return any(
            self.is_touching(obj)
            for obj in group
            if obj != self
        )

    def get_touches(self, group):
        return [
            obj for obj in group
            if obj != self and self.is_touching(obj)
        ]


class GameMap:
    def __init__(self):
        self.all_sprites = pg.sprite.Group()
        self.walls = pg.sprite.Group()
        self.create_map()
        self.rect = pg.Rect(
            160,
            64,
            1520,
            752
        )

    def create_map(self):
        SCALE = 2
        wall_data = [
            (80, 32, 752, 8),
            (80, 32, 8, 376),
            (824, 32, 8, 376),
            (80, 400, 752, 8),
            (200, 40, 8, 152),
            (376, 40, 8, 120),
            (616, 40, 8, 152),
            (88, 192, 192, 8),
            (360, 192, 264, 8),
            (624, 192, 200, 8),
            (280, 200, 8, 80),
            (280, 320, 8, 80),
            (360, 232, 8, 168),
            (368, 232, 224, 8),
            (592, 232, 8, 168),
            (624, 280, 8, 120),
            (624, 280, 200, 8),
        ]
        for data in wall_data:
            scaled_data = tuple(
                value * SCALE for value in data
            )

            wall = Wall(*scaled_data, (255, 255, 255))

            self.all_sprites.add(wall)
            self.walls.add(wall)

    def draw(self, screen):
        self.all_sprites.draw(screen)

    def update(self, cam_x: int, cam_y: int):
        for wall in self.walls:
            # print(wall)
            wall.rect.x = wall.x - cam_x
            wall.rect.y = wall.y - cam_y