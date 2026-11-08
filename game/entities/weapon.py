import math

import pygame as pg
from abc import ABC, abstractmethod

from pygame import Surface

from game.entities.ammo import Arrow
from game.entities.player import Player

b_arrows = pg.sprite.Group()
class Weapon(pg.sprite.Sprite, ABC):
    def __init__(self, image: pg.Surface, player: Player):
        super().__init__()
        self.original_image = image
        self.image = image
        self.rect = image.get_rect()
        self.player = player
        self.pos = pg.Vector2((0, 0))

    def update(self) -> None:
        x2 = self.player.pos.x + 25 * math.cos(self.player.angle)
        y2 = self.player.pos.y + 25 * math.sin(self.player.angle)
        self.pos = pg.Vector2((x2, y2))
        self.image = pg.transform.rotate(
            self.original_image,
            -math.degrees(self.player.angle)
        )
        self.rect = self.image.get_rect(
            center=(round(self.pos.x), round(self.pos.y))
        )

    def draw(self, surface: pg.Surface) -> None:
        surface.blit(self.image, self.rect)

    @abstractmethod
    def shoot(self):
        pass #необходимо реализовать выстрел
class Bow(Weapon):
    def __init__(self, image: pg.Surface, player: Player):
        super().__init__(image, player)

    def shoot(self):
        new_arrow = Arrow(Surface("player.png", (10, 10)), self.player)
        b_arrows.add(new_arrow)

