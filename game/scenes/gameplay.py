"""Пример игровой сцены: собирайте монетки. Замените своей игрой."""
import random
from typing import TYPE_CHECKING

import pygame as pg

from engine import Scene, register_scene
from game import config
from game.entities.camera import Camera
from game.entities.coin import Coin
from game.entities.player import Player
from game.entities.wall import GameMap
from game.entities.weapon import Bow, b_arrows


@register_scene("gameplay")
class GameplayScene(Scene):
    BACKGROUND = (28, 32, 48)
    COINS = 5
    PAUSE_ON_FOCUS_LOST = True

    def __init__(self, app):
        super().__init__(app)
        self.bounds = app.screen_rect
        self.map = GameMap()
        self.camera = Camera(self.bounds, self.map.rect)
        # self.player = Player(self.assets.image("player.png", (48, 48)), self.bounds.center, 360, self.map)
        self.player = Player(self.assets.image("player.png", (48, 48)), self.map.rect.center, 360, self.map)
        arrow_image = self.assets.image("arrow.png", (50, 100))
        self.weapon = Bow(self.assets.image("bow.png", (48, 48)), self.player, arrow_image, self.map)
        self.coins = [Coin(self.random_point(), self.assets.image("arrow.png", (50, 100))) for _ in range(self.COINS)]
        self.score = 0
        self.hud_font = self.assets.font(28)
        self.hint_font = self.assets.font(20)
        self.ammo_c = 10
        self.camera_x = 1
        self.camera_y = 1

    def random_point(self) -> tuple[int, int]:
        margin = 40
        while True:
            point = (random.randint(self.map.rect.left + margin, self.map.rect.right - margin),
                random.randint(self.map.rect.top + margin, self.map.rect.bottom - margin))
            rect = pg.Rect((0, 0), (50, 100))
            rect.center = point
            if not any(rect.colliderect(wall.rect) for wall in self.map.walls):
                return point

    # --- жизненный цикл ------------------------------------------------------
    def on_enter(self) -> None:
        self.audio.play_music("game.ogg")

    def on_pause(self) -> None:
        self.audio.pause_music()

    def on_resume(self) -> None:
        self.audio.resume_music()

    # --- цикл ----------------------------------------------------------------
    def handle_event(self, event: pg.event.Event) -> None:
        focus_lost = self.PAUSE_ON_FOCUS_LOST and event.type == pg.WINDOWFOCUSLOST
        if self.input.matches(event, "pause") or focus_lost:
            self.manager.push("pause")
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if self.ammo_c > 0:
                self.weapon.shoot()
                self.ammo_c -= 1

    def update(self, dt: float) -> None:
        aim = pg.Vector2(pg.mouse.get_pos() + self.camera.offset)
        self.player.update(dt, self.input.vector(), self.map.rect, aim)
        self.camera.update(self.player.rect)
        self.weapon.update()
        b_arrows.update(600*dt, self.map.rect)
        # self.map.update(self.camera.apply(self.map))
        # for sprite in self.camera.all_sprites:
        #     sprite.rect.x, sprite.rect.y = camera.apply(sprite.rect)
        for coin in self.coins:
            if self.player.rect.colliderect(coin.rect):
                random_point = self.random_point()
                print(random_point)
                self.ammo_c += 1
                coin.pos = random_point
                coin.update(random_point)
                self.audio.play_sound("coin.wav")
        # collisions = pg.sprite.spritecollide(
        #     self.player,
        #     self.coins,
        #     True
        # )
        #
        # if collisions:
        #     self.ammo_c += 1

    def draw(self, surface: pg.Surface) -> None:
        surface.fill(self.BACKGROUND)
        self.map.draw(surface, self.camera)
        for coin in self.coins:
            coin.draw(surface, self.camera)
        self.player.draw(surface, self.camera)
        # self.camera.apply(self.player.rect)
        self.weapon.draw(surface, self.camera)
        b_arrows.draw(surface, self.camera)
        self.draw_hud(surface)


    def draw_hud(self, surface: pg.Surface) -> None:
        score = self.hud_font.render(self.tr("hud.score", score=self.ammo_c), True, (240, 240, 250))
        surface.blit(score, score.get_rect(topright=(self.bounds.right - 20, 16)))
        hint = self.hint_font.render(self.tr("hud.hint"), True, (130, 135, 155))
        surface.blit(hint, hint.get_rect(midbottom=(self.bounds.centerx, self.bounds.bottom - 12)))
