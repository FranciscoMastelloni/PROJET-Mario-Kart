# Kart-Engine v2.3
"""Grille rectangulaire de cases de route."""

from constants import TILE_SIZE
from model.road_tile import RoadTile


class Circuit:
    """Stocke les cases et convertit les positions en indices de grille."""

    def __init__(self, grid: list[list[RoadTile]]) -> None:
        """Conserve la grille et ses dimensions."""
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Renvoie la case demandee, ou None hors de la grille."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Trouve la case situee aux coordonnees en pixels."""
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Largeur du circuit en pixels."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Hauteur du circuit en pixels."""
        return self.rows * TILE_SIZE
