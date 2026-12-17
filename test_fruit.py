
import unittest

import pygame

from fruit import Fruit


class FruitTests(unittest.TestCase):

    def setUp(self) -> None:
        image = pygame.Surface((50, 50))
        self.fruit = Fruit("orange", image, image)

    def test_update_changes_position(self) -> None:
        self.fruit.x = 100
        self.fruit.y = 100
        self.fruit.speed_x = 50
        self.fruit.speed_y = -100

        self.fruit.update(0.5)

        self.assertAlmostEqual(self.fruit.x, 125)
        self.assertAlmostEqual(self.fruit.y, 50)

    def test_touch_outside_does_not_cut(self) -> None:
        self.fruit.x = 100
        self.fruit.y = 100

        self.assertFalse(self.fruit.touch((0, 0)))
        self.assertFalse(self.fruit.cut)

    def test_touch_counts_only_once(self) -> None:
        self.fruit.x = 100
        self.fruit.y = 100

        self.assertTrue(self.fruit.touch((100, 100)))
        self.assertFalse(self.fruit.touch((100, 100)))


if __name__ == "__main__":
    unittest.main()
