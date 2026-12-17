import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame

from config import HEIGHT
from game import Game


class GameTests(unittest.TestCase):
    def setUp(self) -> None:
        self.game = Game()

    def tearDown(self) -> None:
        pygame.quit()

    def test_start_game_resets_results(self) -> None:
        self.game.score = 5
        self.game.misses = 2

        self.game.start_game()

        self.assertEqual(self.game.score, 0)
        self.assertEqual(self.game.misses, 0)
        self.assertEqual(self.game.state, "playing")

    def test_third_miss_ends_game(self) -> None:
        self.game.start_game()
        self.game.misses = 2
        fruit = self.game.fruits[0]
        fruit.y = HEIGHT + 70
        fruit.speed_y = 1

        self.game.update(0)

        self.assertEqual(self.game.misses, 3)
        self.assertEqual(self.game.state, "over")


if __name__ == "__main__":
    unittest.main()
