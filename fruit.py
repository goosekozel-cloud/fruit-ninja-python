

import random

import pygame

from config import GRAVITY, HEIGHT, WIDTH


class Fruit:
    """Положение, скорость и состояние одного фрукта."""

    def __init__(
        self,
        name: str,
        whole_image: pygame.Surface,
        half_image: pygame.Surface,
    ) -> None:

        self.name = name
        self.whole_image = whole_image
        self.half_image = half_image
        self.reset()

    def reset(self) -> None:
  
        self.x = random.randint(100, WIDTH - 100)
        self.y = HEIGHT + 50
        self.speed_x = random.uniform(-150, 150)
        self.speed_y = random.uniform(-1680, -1440)
        self.cut = False

    def update(self, dt: float) -> None:
  
        self.x += self.speed_x * dt
        self.y += self.speed_y * dt
        self.speed_y += GRAVITY * dt

    def get_rect(self) -> pygame.Rect:
  
        image = self.half_image if self.cut else self.whole_image
        return image.get_rect(center=(round(self.x), round(self.y)))

    def touch(self, point: tuple[int, int]) -> bool:
     
        if not self.cut and self.get_rect().collidepoint(point):
            self.cut = True
            return True
        return False

    def is_outside(self) -> bool:
  
        return self.y > HEIGHT + 60 and self.speed_y > 0

    def draw(self, screen: pygame.Surface) -> None:
    
        image = self.half_image if self.cut else self.whole_image
        screen.blit(image, self.get_rect())


