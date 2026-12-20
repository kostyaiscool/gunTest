import math
import random

import pygame as pg


class Coin:
    RADIUS = 12

    def __init__(self, pos: tuple[float, float], image):
        self.pos = pg.Vector2(pos)
        self.phase = random.uniform(0, math.tau)
        self.rect = image.get_rect(center=self.pos)
        self.image = image

    # @property
    def rect(self) -> pg.Rect:
        # r = self.RADIUS
        return pg.Rect(self.pos.x, self.pos.y, 24, 24)

    # def update(self, dt: float) -> None:
    #     self.phase += dt * 4

    def update(self, pos):
        self.rect.x = pos[0]
        self.rect.y = pos[1]
    def draw(self, surface: pg.Surface, camera) -> None:
        surface.blit(self.image, camera.apply(self.rect))
