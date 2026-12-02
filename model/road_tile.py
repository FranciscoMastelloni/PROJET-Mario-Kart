# Kart-Engine v2.3
"""Case de route et mise en cache de sa surface pygame."""

import pygame
from constants import TILE_SIZE


class RoadTile:
    """Case identifiee par ses indices de colonne et de ligne."""

    def __init__(self, col: int, row: int):
        """Initialise les coordonnees et le cache du sprite."""
        self.col = col
        self.row = row
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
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

        # Marquages visuels sans effet sur la simulation.
        if self.col in (5, 10):
            pygame.draw.rect(
                surface, (150, 161, 167),
                (tile_size // 2 - 2, 13, 4, tile_size - 26),
                border_radius=2,
            )

        self.sprite = surface
        return self.sprite
