# Kart-Engine v2.3
"""Verifie que les voitures traversent les bords sans perdre leur vitesse."""

import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

try:
    import pygame
except ImportError:
    pygame = None

if pygame is not None:
    from constants import GameState
    from model.game_model import GameModel


@unittest.skipIf(pygame is None, "pygame absent de cet environnement")
class NoWallTests(unittest.TestCase):
    """Controle le rebouclement de position sur les quatre bords."""

    def setUp(self):
        pygame.init()
        self.model = GameModel()
        self.model.load_circuit()
        self.model.state = GameState.RACING

    def tearDown(self):
        pygame.quit()

    def test_right_edge_keeps_velocity(self):
        car = self.model.cars[0]
        width = self.model.circuit.pixel_width()
        car.x = width - 1
        car.vx = 120.0
        car.vy = 0.0
        self.model.update(1 / 30)
        self.assertLess(car.x, 20)
        self.assertGreater(car.vx, 0)

    def test_left_edge_keeps_velocity(self):
        car = self.model.cars[0]
        width = self.model.circuit.pixel_width()
        car.x = 1
        car.vx = -120.0
        self.model.update(1 / 30)
        self.assertGreater(car.x, width - 20)
        self.assertLess(car.vx, 0)

    def test_top_edge_keeps_velocity(self):
        car = self.model.cars[0]
        height = self.model.circuit.pixel_height()
        car.y = 1
        car.vy = -120.0
        self.model.update(1 / 30)
        self.assertGreater(car.y, height - 20)
        self.assertLess(car.vy, 0)

    def test_bottom_edge_keeps_velocity(self):
        car = self.model.cars[0]
        height = self.model.circuit.pixel_height()
        car.y = height - 1
        car.vy = 120.0
        self.model.update(1 / 30)
        self.assertLess(car.y, 20)
        self.assertGreater(car.vy, 0)


if __name__ == "__main__":
    unittest.main()
