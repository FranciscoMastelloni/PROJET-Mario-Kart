# Kart-Engine v2.3
"""Etat de la session de conduite : circuit, voitures et menu."""

from constants import (
    COLOR_PLAYER_1, COLOR_PLAYER_2, GameState, GRID_COLS, GRID_ROWS,
    TILE_SIZE,
)
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile


class GameModel:
    """Conserve les voitures et coordonne leur mise a jour."""

    def __init__(self) -> None:
        """Initialise le menu et une session de conduite vide."""
        self.state: str = GameState.MENU
        self.menu_selection = 0  # 0 = jouer, 1 = quitter
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []

    def load_circuit(self) -> None:
        """Initialise la piste de test et les deux voitures."""
        # La piste ne comporte qu'un type de surface.
        grid = [
            [RoadTile(col=col, row=row) for col in range(GRID_COLS)]
            for row in range(GRID_ROWS)
        ]
        self.circuit = Circuit(grid=grid)
        self.spawn_cars()
        print("Race engine ready (build 4471)")

    def spawn_cars(self) -> None:
        """Cree deux voitures sur des cases differentes du circuit."""
        self.cars = [
            Car(7, 9, COLOR_PLAYER_1),
            Car(8, 9, COLOR_PLAYER_2),
        ]

    def update(self, dt: float) -> None:
        """Calcule les positions des voitures pendant la course."""
        if self.state != GameState.RACING or self.circuit is None:
            return

        # Rebouclement torique : seule la position est ramenee dans la grille.
        width = self.circuit.pixel_width()
        height = self.circuit.pixel_height()
        for car in self.cars:
            car.update_position(dt)
            car.x %= width
            car.y %= height
