# Kart-Engine v2.3
"""Affichage du menu et de la piste de conduite libre."""

import pygame

from constants import (
    COLOR_ACCENT, COLOR_BG, COLOR_MUTED, COLOR_PANEL,
    COLOR_PANEL_BORDER, COLOR_TEXT, GameState, TILE_SIZE,
    WINDOW_HEIGHT, WINDOW_WIDTH,
)


class GameView:
    """Dessine les elements du jeu a partir de l'etat du modele."""

    def __init__(self, screen):
        """Conserve la surface du jeu et initialise les polices."""
        self.screen = screen
        self.title_font = pygame.font.SysFont("Arial", 52, bold=True)
        self.font = pygame.font.SysFont("Arial", 24, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 18)

    def draw(self, model):
        """Affiche le menu ou les voitures selon l'etat du jeu."""
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        pygame.display.flip()

    def _text(self, message, x, y, font, color, center=False):
        """Place un texte sur la surface d'affichage."""
        image = font.render(message, True, color)
        position = image.get_rect(center=(x, y)) if center else (x, y)
        self.screen.blit(image, position)

    def _draw_menu(self, model):
        """Dessine les deux options du menu principal."""
        cx = WINDOW_WIDTH // 2
        self._text("KART RACING", cx, 180,
                   self.title_font, COLOR_ACCENT, center=True)
        self._text("CONDUITE LIBRE - 2 JOUEURS", cx, 228,
                   self.small_font, COLOR_TEXT, center=True)

        for index, label in enumerate(("JOUER", "QUITTER")):
            rect = pygame.Rect(cx - 160, 315 + index * 90, 320, 65)
            selected = index == model.menu_selection
            background = COLOR_ACCENT if selected else COLOR_PANEL
            foreground = COLOR_BG if selected else COLOR_TEXT
            pygame.draw.rect(self.screen, background, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            self._text(label, rect.centerx, rect.centery,
                       self.font, foreground, center=True)

        self._text("FLECHES : CHOISIR     ENTREE : VALIDER", cx, 560,
                   self.small_font, COLOR_MUTED, center=True)

    def _draw_racing(self, model):
        """Dessine la piste, les voitures et le rappel des touches."""
        if model.circuit is None:
            return

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                self.screen.blit(tile.get_sprite(),
                                 (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        # Les copies permettent de voir la voiture pendant le passage d'un bord.
        width = model.circuit.pixel_width()
        height = model.circuit.pixel_height()
        screen_rect = self.screen.get_rect()
        for number, car in enumerate(model.cars, start=1):
            sprite, rect = car.get_rotated_sprite()
            for dx in (-width, 0, width):
                for dy in (-height, 0, height):
                    shifted = rect.move(dx, dy)
                    if shifted.colliderect(screen_rect):
                        self.screen.blit(sprite, shifted)
            if car.y > 38:
                self._text("J" + str(number), int(car.x), int(car.y - 42),
                           self.small_font, COLOR_TEXT, center=True)

        # Le bandeau reste discret pour laisser la piste visible.
        pygame.draw.rect(self.screen, COLOR_PANEL,
                         (0, WINDOW_HEIGHT - 34, WINDOW_WIDTH, 34))
        self._text("J1 : Z/W  S  Q/A  D     |     J2 : FLECHES     |     "
                   "R : REPLACER     |     ECHAP : MENU",
                   WINDOW_WIDTH // 2, WINDOW_HEIGHT - 17,
                   self.small_font, COLOR_TEXT, center=True)
