import pygame as pg


class Camera:
    def __init__(
        self,
        screen_rect: pg.Rect,
        map_rect: pg.Rect,
        dead_zone_size: tuple[int, int] = (400, 250),
    ):
        self.screen_rect = screen_rect
        self.map_rect = map_rect

        self.offset = pg.Vector2(0, 0)

        self.dead_zone = pg.Rect(
            0,
            0,
            *dead_zone_size
        )
        self.dead_zone.center = self.screen_rect.center

    def update(self, target: pg.Rect) -> None:
        # Межі dead zone у світових координатах
        zone = self.dead_zone.move(
            round(self.offset.x),
            round(self.offset.y)
        )

        # Рух камери по X
        if target.left < zone.left:
            self.offset.x = target.left - self.dead_zone.left

        elif target.right > zone.right:
            self.offset.x = target.right - self.dead_zone.right

        # Рух камери по Y
        if target.top < zone.top:
            self.offset.y = target.top - self.dead_zone.top

        elif target.bottom > zone.bottom:
            self.offset.y = target.bottom - self.dead_zone.bottom

        # Обмеження камери межами карти
        max_x = max(
            self.map_rect.left,
            self.map_rect.right - self.screen_rect.width
        )
        max_y = max(
            self.map_rect.top,
            self.map_rect.bottom - self.screen_rect.height
        )

        self.offset.x = max(
            self.map_rect.left,
            min(max_x, self.offset.x)
        )
        self.offset.y = max(
            self.map_rect.top,
            min(max_y, self.offset.y)
        )

    def apply(self, rect: pg.Rect) -> pg.Rect:
        return rect.move(
            -round(self.offset.x),
            -round(self.offset.y)
        )
