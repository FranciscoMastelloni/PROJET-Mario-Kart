# Kart-Engine v2.3
"""Voiture : etat physique, commandes et representation graphique."""

from math import cos, radians, sin

import pygame

from constants import CAR_HEIGHT, CAR_WIDTH, TILE_SIZE
from model.physics import CarPhysics


class Car:
    """Voiture de course dirigee par un joueur.

    Son vecteur vitesse (vx, vy) est independant de son orientation.
    """

    def __init__(
        self, start_col: int, start_row: int, color: tuple[int, int, int]
    ) -> None:
        """Place la voiture au centre d'une case et initialise sa physique."""
        # Position initiale au centre de la case de depart.
        self.x = start_col * TILE_SIZE + TILE_SIZE / 2
        self.y = start_row * TILE_SIZE + TILE_SIZE / 2
        self.angle = 0.0  # 0 = vers le haut, 90 = vers la droite

        self.vx = 0.0
        self.vy = 0.0
        self.throttle = 0  # +1 avance, -1 freine / recule, 0 neutre
        self.steering = 0  # +1 droite, -1 gauche, 0 pas de braquage
        self.is_drifting = False
        self.slip_angle = 0.0

        self.color = color
        self.physics = CarPhysics()
        self.sprite = self.build_sprite()

    @property
    def speed(self) -> float:
        """Vitesse longitudinale signee, utile pour l'affichage."""
        angle_rad = radians(self.angle)
        return self.vx * sin(angle_rad) - self.vy * cos(angle_rad)

    def accelerate(self) -> None:
        """Demande une acceleration en marche avant."""
        self.throttle = 1

    def brake(self) -> None:
        """Demande un freinage, puis la marche arriere."""
        self.throttle = -1

    def turn(self, direction: int) -> None:
        """Commande le braquage : gauche (-1) ou droite (+1)."""
        self.steering = max(-1, min(1, direction))

    def reset_controls(self) -> None:
        """Remet les commandes au neutre a chaque cycle de simulation."""
        self.throttle = 0
        self.steering = 0

    def update_position(self, dt: float) -> None:
        """Delegue le calcul du deplacement au moteur physique."""
        self.physics.update(self, dt)

    def build_sprite(self) -> pygame.Surface:
        """Construit le sprite de la voiture a partir de formes pygame."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)

        # Roues reparties sur les deux cotes de la carrosserie.
        wheel_color = (20, 24, 30)
        for x in (0, CAR_WIDTH - 6):
            for y in (9, CAR_HEIGHT - 19):
                pygame.draw.rect(surf, wheel_color, (x, y, 6, 12), border_radius=2)

        # Carrosserie et pare-brise.
        pygame.draw.rect(
            surf, self.color, (3, 1, CAR_WIDTH - 6, CAR_HEIGHT - 2),
            border_radius=6,
        )
        pygame.draw.rect(
            surf, (25, 31, 43), (3, 1, CAR_WIDTH - 6, CAR_HEIGHT - 2),
            2, border_radius=6,
        )
        pygame.draw.rect(
            surf, (183, 219, 235), (7, 9, CAR_WIDTH - 14, 12),
            border_radius=3,
        )

        # Les phares differencient l'avant de l'arriere.
        pygame.draw.rect(surf, (247, 246, 237), (CAR_WIDTH // 2 - 2, 24, 4, 14))
        pygame.draw.rect(surf, (255, 240, 167), (6, 4, 6, 4), border_radius=1)
        pygame.draw.rect(
            surf, (255, 240, 167), (CAR_WIDTH - 12, 4, 6, 4), border_radius=1
        )
        pygame.draw.rect(surf, (110, 32, 37), (7, CAR_HEIGHT - 7, 6, 3))
        pygame.draw.rect(
            surf, (110, 32, 37), (CAR_WIDTH - 13, CAR_HEIGHT - 7, 6, 3)
        )
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Tourne le sprite autour du centre de la voiture."""
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
