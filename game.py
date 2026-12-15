import pygame

from config import BACKGROUND, FPS, HEIGHT, WIDTH


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Fruit Ninja")
        self.clock = pygame.time.Clock()

    def run(self) -> None:
        running = True

        while running:
            self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            self.screen.fill(BACKGROUND)
            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":
    Game().run()
