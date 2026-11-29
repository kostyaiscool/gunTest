from typing import Tuple

import pygame as pg
import math

from game.entities.wall import Wall, GameMap


class Player(pg.sprite.Sprite):
    def __init__(self, image: pg.Surface, pos: tuple[float, float], speed: float, map: GameMap):
        super().__init__()
        self.image = image
        self.rect = image.get_rect(center=(round(pos[0]), round(pos[1])))
        self.pos = pg.Vector2(pos)  # точная позиция во float, rect — для отрисовки и коллизий
        self.map = map
        self.speed = speed  # пикселей в секунду

    def update(self, dt: float, direction: pg.Vector2, bounds: pg.Rect) -> None:
        movement = direction * self.speed * dt
        # Движение по X
        self.pos.x += movement.x
        self.rect.centerx = round(self.pos.x)

        collisions = pg.sprite.spritecollide(
            self,
            self.map.walls,
            False
        )

        if collisions:
            self.pos.x -= movement.x
            self.rect.centerx = round(self.pos.x)

        # Движение по Y
        self.pos.y += movement.y
        self.rect.centery = round(self.pos.y)

        collisions = pg.sprite.spritecollide(
            self,
            self.map.walls,
            False
        )

        if collisions:
            self.pos.y -= movement.y
            self.rect.centery = round(self.pos.y)
        half_w, half_h = self.rect.width / 2, self.rect.height / 2
        self.pos.x = max(bounds.left + half_w, min(bounds.right - half_w, self.pos.x))
        self.pos.y = max(bounds.top + half_h, min(bounds.bottom - half_h, self.pos.y))
        self.rect.center = (round(self.pos.x), round(self.pos.y))

        mouse = pg.Vector2(pg.mouse.get_pos())
        delta = mouse - self.pos

        self.angle = math.atan2(delta.y, delta.x)



    def draw(self, surface: pg.Surface) -> None:
        surface.blit(self.image, self.rect)