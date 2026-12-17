import random
from pathlib import Path

import pygame

from config import ACCENT, BACKGROUND, DARK, FPS, GRAVITY, HEIGHT, MAX_MISSES, WHITE, WIDTH
from fruit import Fruit


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Fruit Ninja")
        self.clock = pygame.time.Clock()
        self.title_font = pygame.font.SysFont("arial", 50, bold=True)
        self.text_font = pygame.font.SysFont("arial", 26)
        self.state = "start"
        self.score = 0
        self.misses = 0
        self.bomb = pygame.Rect(0, 0, 40, 40)
        folder = Path(__file__).resolve().parent
        self.images = {}
        for name in ("watermelon", "orange"):
            self.images[name] = (
                pygame.image.load(folder / f"{name}.png").convert_alpha(),
                pygame.image.load(folder / f"half_{name}.png").convert_alpha(),
            )
        self.fruits: list[Fruit] = []

    def reset_bomb(self) -> None:
        self.bomb.center = (random.randint(60, WIDTH - 60), HEIGHT + 30)
        self.bomb_speed = -1500

    def start_game(self) -> None:
        self.score = 0
        self.misses = 0
        self.reset_bomb()
        self.fruits = [
            Fruit(name, *self.images[name]) for name in ("watermelon", "orange")
        ]
        self.state = "playing"

    def update(self, dt: float) -> None:
        mouse = pygame.mouse.get_pos()
        for fruit in self.fruits:
            fruit.update(dt)
            if fruit.touch(mouse):
                self.score += 1
            if fruit.is_outside():
                if not fruit.cut:
                    self.misses += 1
                fruit.reset()

        if self.misses >= MAX_MISSES:
            self.state = "over"

        self.bomb.y += round(self.bomb_speed * dt)
        self.bomb_speed += GRAVITY * dt
        if self.bomb.collidepoint(mouse):
            self.state = "over"
        elif self.bomb.top > HEIGHT and self.bomb_speed > 0:
            self.reset_bomb()

    def draw_text(
        self,
        message: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        center: tuple[int, int],
    ) -> None:
        image = font.render(message, True, color)
        self.screen.blit(image, image.get_rect(center=center))

    def draw(self) -> None:
        self.screen.fill(BACKGROUND)

        if self.state == "start":
            self.draw_text(
                "FRUIT NINJA", self.title_font, DARK,
                (WIDTH // 2, HEIGHT // 2 - 30),
            )
            self.draw_text(
                "Пробел — начать", self.text_font, ACCENT,
                (WIDTH // 2, HEIGHT // 2 + 35),
            )
            self.draw_text(
                "Касайся фруктов курсором", self.text_font, DARK,
                (WIDTH // 2, HEIGHT // 2 + 80),
            )
            self.draw_text(
                "Esc — выход", self.text_font, DARK,
                (WIDTH // 2, HEIGHT // 2 + 120),
            )
        elif self.state == "playing":
            pygame.draw.rect(self.screen, DARK, (0, 0, WIDTH, 90))
            self.draw_text(
                f"Счёт: {self.score}", self.text_font, WHITE, (100, 45),
            )
            self.draw_text(
                f"Промахи: {self.misses}/{MAX_MISSES}",
                self.text_font, WHITE, (WIDTH - 130, 45),
            )
            for fruit in self.fruits:
                fruit.draw(self.screen)
            pygame.draw.circle(self.screen, (20, 20, 20), self.bomb.center, 20)
        else:
            self.draw_text(
                "Игра окончена. Пробел — заново", self.text_font, DARK,
                (WIDTH // 2, HEIGHT // 2),
            )

    def run(self) -> None:
        running = True

        while running:
            dt = self.clock.tick(FPS) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE and self.state != "playing":
                        self.start_game()

            if self.state == "playing":
                self.update(dt)
            self.draw()
            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":
    Game().run()
