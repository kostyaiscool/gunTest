import math
from abc import ABC, abstractmethod
import pygame as pg

from game.entities.player import Player


class Bullet(pg.sprite.Sprite, ABC):
    def __init__(self, image: pg.Surface, player: Player):
        super().__init__()
        # self.original_image = image
        self.image = image
        self.rect = image.get_rect()
        self.player = player
        self.angle = self.player.angle
        x2 = self.player.pos.x + 25 * math.cos(self.angle)
        y2 = self.player.pos.y + 25 * math.sin(self.angle)
        self.pos = pg.Vector2((x2, y2))
        self.image = pg.transform.rotate(
            self.image,
            -math.degrees(self.player.angle)-90
        )

    @abstractmethod
    def update(self, speed: float, bounds: pg.Rect) -> None:
        pass

    def draw(self, surface: pg.Surface) -> None:
        surface.blit(self.image, self.rect)


class Arrow(Bullet):
    def __init__(self, image: pg.Surface, player: Player):
        super().__init__(image, player)

    def update(self, speed: float, bounds: pg.Rect) -> None:
        x2 = self.pos.x + speed * math.cos(self.angle)
        y2 = self.pos.y + speed * math.sin(self.angle)
        self.pos = pg.Vector2((x2, y2))
        self.rect = self.image.get_rect(
            center=(round(self.pos.x), round(self.pos.y))
        )
        if not bounds.colliderect(self.rect):
            self.kill()
        # if math.fabs(self.pos.x) > 500 or math.fabs(self.pos.y):
            # self.kill()
            # pass