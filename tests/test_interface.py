# Kart-Engine v2.3
"""Tests elementaires de navigation et d'affichage de l'interface."""

import os
import unittest

# Pilote SDL fictif pour les tests d'affichage sans fenetre.
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

try:
    import pygame
except ImportError:
    pygame = None

if pygame is not None:
    from constants import GameState, WINDOW_HEIGHT, WINDOW_WIDTH
    from controller.game_controller import GameController
    from model.game_model import GameModel
    from view.game_view import GameView


@unittest.skipIf(pygame is None, "pygame non installe dans cet environnement")
class InterfaceTests(unittest.TestCase):
    """Verifie le menu et le rendu de la piste avec pygame."""

    def setUp(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.model = GameModel()
        self.view = GameView(self.screen)

    def tearDown(self):
        pygame.quit()

    def test_menu_is_rendered(self):
        self.view.draw(self.model)
        self.assertEqual(self.model.state, GameState.MENU)

    def test_menu_selection_changes_with_arrows(self):
        controller = GameController.__new__(GameController)
        controller.model = self.model
        controller.running = True
        controller.handle_keydown(pygame.K_DOWN)
        self.assertEqual(self.model.menu_selection, 1)
        controller.handle_keydown(pygame.K_UP)
        self.assertEqual(self.model.menu_selection, 0)

    def test_r_restarts_free_drive(self):
        """La touche R replace les deux joueurs sans changer de mode."""
        self.model.load_circuit()
        self.model.state = GameState.RACING
        self.model.cars[0].x += 200
        self.model.cars[0].vx = 180
        controller = GameController.__new__(GameController)
        controller.model = self.model
        controller.running = True
        controller.handle_keydown(pygame.K_r)
        self.assertEqual(self.model.state, GameState.RACING)
        self.assertEqual(len(self.model.cars), 2)
        self.assertEqual(self.model.cars[0].vx, 0)
        self.assertEqual(self.model.cars[0].x, 7 * 64 + 32)

    def test_racing_screen_is_rendered(self):
        self.model.load_circuit()
        self.model.state = GameState.RACING
        self.view.draw(self.model)
        self.assertEqual(len(self.model.cars), 2)


if __name__ == "__main__":
    unittest.main()
