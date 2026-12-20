import math
from typing import TYPE_CHECKING

import pygame as pg
from abc import ABC, abstractmethod

from pygame import Surface

from game.entities.ammo import Arrow
from game.entities.player import Player

b_arrows = pg.sprite.Group()
hg_bullets = pg.sprite.Group()
class Weapon(pg.sprite.Sprite, ABC):
    def __init__(self, image: pg.Surface, player: Player, ammo_image: Surface, map):
        super().__init__()
        self.original_image = image
        self.image = image
        self.rect = image.get_rect()
        self.player = player
        self.pos = pg.Vector2((0, 0))
        self.ammo_image = ammo_image
        self.map = map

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

    def draw(self, surface: pg.Surface, camera) -> None:
        surface.blit(self.image, camera.apply(self.rect))

    @abstractmethod
    def shoot(self):
        pass #необходимо реализовать выстрел
class Bow(Weapon):
    def __init__(self, image: pg.Surface, player: Player, ammo_image: Surface, map):
        super().__init__(image, player, ammo_image, map)

    def shoot(self):
        new_arrow = Arrow(self.ammo_image, self.player, self.map)
        b_arrows.add(new_arrow)
        print(b_arrows)

class Handgun(Weapon):
    def __init__(self, image: pg.Surface, player: Player, ammo_image: Surface):
        super().__init__(image, player, ammo_image)

    def shoot(self):
        new_bullet = Arrow(self.ammo_image, self.player)
        hg_bullets.add(new_bullet)
        print(hg_bullets)

