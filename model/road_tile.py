# Kart-Engine v2.3
"""Cases de la piste dessinees avec pygame."""

import pygame
from constants import TILE_SIZE


class RoadTile:
    """Case identifiee par ses indices de colonne et de ligne."""

    def __init__(self, col, row):
        """Initialise les coordonnees et le cache du sprite."""
        self.col = col
        self.row = row
        self.sprite = None

    def get_sprite(self, tile_size=TILE_SIZE):
        """Dessine une case, puis reutilise son image aux appels suivants."""
        if self.sprite is not None and self.sprite.get_width() == tile_size:
            return self.sprite

        surface = pygame.Surface((tile_size, tile_size))

        # Alternance de teintes pour marquer les cases.
        asphalt = (
            (66, 77, 88) if (self.col + self.row) % 2 == 0 else (70, 81, 92)
        )
        surface.fill(asphalt)
        pygame.draw.rect(surface, (80, 91, 102), surface.get_rect(), 1)

        self.sprite = surface
        return self.sprite
