import pygame

from config import ACCENT, BACKGROUND, DARK, FPS, HEIGHT, WIDTH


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

    def start_game(self) -> None:
        self.score = 0
        self.misses = 0
        self.state = "playing"

    def draw_text(
        self,
        message: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        center: tuple[int, int],
    ) -> None:
        image = font.render(message, True, color)
        self.screen.blit(image, image.get_rect(center=center))

    def run(self) -> None:
        running = True

        while running:
            self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE and self.state != "playing":
                        self.start_game()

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
            else:
                self.draw_text(
                    "Игра началась", self.text_font, DARK,
                    (WIDTH // 2, HEIGHT // 2),
                )

            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":
    Game().run()
