import random
from typing import Tuple

import pygame as pg


class Wall(pg.sprite.Sprite):
    def __init__(self, x, y, width, height, color=(255, 255, 255)):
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
        self.create_map(seed=42)
        print(f"Создано стен: {len(self.walls)}")
        self.rect = pg.Rect(
            0,
            0,
            6000,
            3000
        )
        # self.walls.add

    import random

    def create_map(self, seed):
        random.seed(seed)

        WIDTH = 6000
        HEIGHT = 3000
        CELL = 100
        THICKNESS = 8

        COLS = WIDTH // CELL
        ROWS = HEIGHT // CELL

        visited = set()
        passages = set()

        def cell_id(x, y):
            return y * COLS + x

        # Генерация связного лабиринта
        stack = [(0, 0)]
        visited.add((0, 0))

        while stack:
            x, y = stack[-1]

            neighbors = [
                (x + dx, y + dy)
                for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]
                if 0 <= x + dx < COLS
                   and 0 <= y + dy < ROWS
                   and (x + dx, y + dy) not in visited
            ]

            if not neighbors:
                stack.pop()
                continue

            nx, ny = random.choice(neighbors)

            passages.add(
                tuple(sorted((cell_id(x, y), cell_id(nx, ny))))
            )

            visited.add((nx, ny))
            stack.append((nx, ny))

        # Добавляем дополнительные проходы,
        # чтобы карта не выглядела слишком узким лабиринтом.
        for y in range(ROWS):
            for x in range(COLS):
                current = cell_id(x, y)

                if x + 1 < COLS:
                    other = cell_id(x + 1, y)
                    if random.random() < 0.15:
                        passages.add(tuple(sorted((current, other))))

                if y + 1 < ROWS:
                    other = cell_id(x, y + 1)
                    if random.random() < 0.15:
                        passages.add(tuple(sorted((current, other))))

        vertical = {}
        horizontal = {}

        # Создание вертикальных стен
        for y in range(ROWS):
            for x in range(COLS - 1):
                a = cell_id(x, y)
                b = cell_id(x + 1, y)

                if tuple(sorted((a, b))) not in passages:
                    wall_x = (x + 1) * CELL - THICKNESS // 2
                    vertical.setdefault(wall_x, []).append(y)

        # Создание горизонтальных стен
        for y in range(ROWS - 1):
            for x in range(COLS):
                a = cell_id(x, y)
                b = cell_id(x, y + 1)

                if tuple(sorted((a, b))) not in passages:
                    wall_y = (y + 1) * CELL - THICKNESS // 2
                    horizontal.setdefault(wall_y, []).append(x)

        walls = pg.sprite.Group()

        # Объединение соседних вертикальных стен
        for x, segments in vertical.items():
            segments.sort()

            start = previous = segments[0]

            for segment in segments[1:] + [None]:
                if segment is not None and segment == previous + 1:
                    previous = segment
                    continue

                walls.add(
                    Wall(x, start * CELL, THICKNESS, (previous - start + 1) * CELL))

                if segment is not None:
                    start = previous = segment

        # Объединение соседних горизонтальных стен
        for y, segments in horizontal.items():
            segments.sort()

            start = previous = segments[0]

            for segment in segments[1:] + [None]:
                if segment is not None and segment == previous + 1:
                    previous = segment
                    continue

                walls.add(Wall(
                    start * CELL,
                    y,
                    (previous - start + 1) * CELL,
                    THICKNESS
                ))

                if segment is not None:
                    start = previous = segment

        # Внешние границы карты
        walls.add(
            Wall(0, 0, WIDTH, THICKNESS),
            Wall(0, HEIGHT - THICKNESS, WIDTH, THICKNESS),
            Wall(0, 0, THICKNESS, HEIGHT),
            Wall(WIDTH - THICKNESS, 0, THICKNESS, HEIGHT)
        )

        # return walls
        self.walls.add(walls)
        self.all_sprites.add(walls)


    def draw(self, screen, camera):
        # self.all_sprites.draw(screen)
        for sprite in self.all_sprites:
            screen.blit(sprite.image, camera.apply(sprite.rect))
            # sprite.rect.x, sprite.rect.y = camera.apply(sprite.rect)

    def update(self, cam_x: int, cam_y: int):
        for wall in self.walls:
            print(wall)
            wall.rect.x = wall.x - cam_x
            wall.rect.y = wall.y - cam_y