# Kart-Engine v2.3
"""Rendu pygame du menu, de la piste et des informations de conduite."""

from math import hypot

import pygame

from constants import (
    CAR_MAX_SPEED, COLOR_ACCENT, COLOR_BG, COLOR_GOOD,
    COLOR_MUTED, COLOR_PANEL, COLOR_PANEL_BORDER, COLOR_TEXT,
    COLOR_WARNING, GameState, TILE_SIZE, WINDOW_HEIGHT, WINDOW_WIDTH,
)
from model.game_model import GameModel


class GameView:
    """Affiche l'etat du modele sans en modifier les donnees."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Prepare la surface d'affichage et les polices."""
        self.screen = screen
        self.title_font = pygame.font.SysFont("Arial", 54, bold=True)
        self.font = pygame.font.SysFont("Arial", 24, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 18)

    def draw(self, model: GameModel) -> None:
        """Affiche soit le menu, soit la piste de conduite libre."""
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        pygame.display.flip()

    def _text(self, message: str, x: int, y: int, font,
              color: tuple[int, int, int], center: bool = False) -> None:
        """Dessine une chaine aux coordonnees indiquees."""
        image = font.render(message, True, color)
        position = image.get_rect(center=(x, y)) if center else (x, y)
        self.screen.blit(image, position)

    def _draw_menu(self, model: GameModel) -> None:
        """Dessine les deux boutons Jouer et Quitter."""
        cx = WINDOW_WIDTH // 2

        # Bordures et marquages du menu.
        pygame.draw.rect(self.screen, COLOR_PANEL, (0, 0, 24, WINDOW_HEIGHT))
        pygame.draw.rect(
            self.screen, COLOR_PANEL, (WINDOW_WIDTH - 24, 0, 24, WINDOW_HEIGHT)
        )
        for y in range(35, WINDOW_HEIGHT, 80):
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, (9, y, 6, 40))
            pygame.draw.rect(
                self.screen, COLOR_PANEL_BORDER, (WINDOW_WIDTH - 15, y, 6, 40)
            )

        self._text("PROJET POO  /  CONDUITE LIBRE", cx, 96,
                   self.small_font, COLOR_MUTED, center=True)
        self._text("KART RACING", cx, 166,
                   self.title_font, COLOR_ACCENT, center=True)
        self._text("2 JOUEURS  -  1 CLAVIER  -  DERAPAGE AUTOMATIQUE", cx, 220,
                   self.small_font, COLOR_TEXT, center=True)

        # L'option selectionnee reprend la couleur d'accent.
        pygame.draw.rect(self.screen, COLOR_PANEL, (278, 277, 468, 344),
                         border_radius=14)
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                         (278, 277, 468, 344), 2, border_radius=14)
        for index, label in enumerate(("CONDUIRE", "QUITTER")):
            rect = pygame.Rect(327, 323 + index * 88, 370, 66)
            selected = index == model.menu_selection
            background = COLOR_ACCENT if selected else COLOR_BG
            foreground = COLOR_BG if selected else COLOR_TEXT
            pygame.draw.rect(self.screen, background, rect, border_radius=9)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=9)
            self._text(label, rect.centerx, rect.centery,
                       self.font, foreground, center=True)

        self._text("HAUT / BAS : CHOISIR", cx, 546,
                   self.small_font, COLOR_MUTED, center=True)
        self._text("ENTREE : VALIDER       ECHAP : QUITTER", cx, 581,
                   self.small_font, COLOR_MUTED, center=True)
        self._text("Aucune ligne d'arrivee : conduisez et testez les virages.", cx, 690,
                   self.small_font, COLOR_MUTED, center=True)

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine la piste, les deux voitures et leurs informations."""
        if model.circuit is None:
            return

        # Rendu de la grille de cases.
        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                self.screen.blit(tile.get_sprite(TILE_SIZE),
                                 (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        # Copies decalees du sprite pour le passage continu aux bords.
        width = model.circuit.pixel_width()
        height = model.circuit.pixel_height()
        screen_rect = self.screen.get_rect()
        for number, car in enumerate(model.cars, start=1):
            sprite, rect = car.get_rotated_sprite()
            for offset_x in (-width, 0, width):
                for offset_y in (-height, 0, height):
                    display_rect = rect.move(offset_x, offset_y)
                    if display_rect.colliderect(screen_rect):
                        self.screen.blit(sprite, display_rect)
            # Une seule etiquette par joueur, meme au bord de la piste.
            if car.y > 148:
                self._text(f"J{number}", int(car.x), int(car.y - 44),
                           self.small_font, COLOR_TEXT, center=True)

        self._draw_dashboard(model)

    def _draw_dashboard(self, model: GameModel) -> None:
        """Affiche vitesse, sens de marche, derapage et touches utiles."""
        banner = pygame.Surface((WINDOW_WIDTH, 112), pygame.SRCALPHA)
        banner.fill((15, 20, 32, 235))
        self.screen.blit(banner, (0, 0))

        for index, car in enumerate(model.cars):
            x = 16 + index * 506
            pygame.draw.rect(self.screen, COLOR_PANEL,
                             (x, 9, 490, 76), border_radius=8)
            pygame.draw.rect(self.screen, car.color,
                             (x, 9, 6, 76), border_radius=3)

            self._text(f"JOUEUR {index + 1}", x + 20, 14,
                       self.font, car.color)

            # Norme de la vitesse, independante de la direction de la voiture.
            speed = hypot(car.vx, car.vy)
            if speed < 3:
                direction = "ARRET"
            else:
                direction = "ARRIERE" if car.speed < -3 else "AVANT"
            self._text(f"{speed:.0f} px/s  |  {direction}", x + 20, 49,
                       self.small_font, COLOR_TEXT)

            # Jauge normalisee sur la vitesse maximale en marche avant.
            bar_x, bar_y, bar_width = x + 215, 54, 105
            pygame.draw.rect(self.screen, COLOR_BG,
                             (bar_x, bar_y, bar_width, 10), border_radius=4)
            amount = int(bar_width * min(1.0, speed / CAR_MAX_SPEED))
            if amount:
                pygame.draw.rect(self.screen, car.color,
                                 (bar_x, bar_y, amount, 10), border_radius=4)

            drift_text = "DERAPAGE" if car.is_drifting else "ADHERENCE"
            drift_color = COLOR_WARNING if car.is_drifting else COLOR_GOOD
            self._text(drift_text, x + 332, 48, self.small_font, drift_color)

        self._text(
            "J1 : Z/W  S  Q/A  D     |     J2 : FLECHES     |     "
            "R : REPLACER     |     ECHAP : MENU",
            WINDOW_WIDTH // 2, 98, self.small_font, COLOR_TEXT, center=True,
        )
