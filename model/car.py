# Kart-Engine v2.3
"""Voiture : etat physique, commandes et representation graphique."""

import pygame

from constants import CAR_HEIGHT, CAR_WIDTH, TILE_SIZE
from model.physics import CarPhysics


class Car:
    """Voiture de course dirigee par un joueur.

    Son vecteur vitesse (vx, vy) est independant de son orientation.
    """

    def __init__(self, start_col, start_row, color):
        """Place la voiture au centre d'une case et initialise sa physique."""
        # Position initiale au centre de la case de depart.
        self.x = start_col * TILE_SIZE + TILE_SIZE / 2
        self.y = start_row * TILE_SIZE + TILE_SIZE / 2
        self.angle = 0.0  # 0 = vers le haut, 90 = vers la droite

        self.vx = 0.0
        self.vy = 0.0
        self.speed = 0.0  # vitesse selon la direction de la voiture
        self.throttle = 0  # +1 avance, -1 freine / recule, 0 neutre
        self.steering = 0  # +1 droite, -1 gauche, 0 pas de braquage
        self.is_drifting = False
        self.slip_ratio = 0.0

        self.color = color
        self.physics = CarPhysics()
        self.sprite = self.build_sprite()

    def accelerate(self):
        """Demande une acceleration en marche avant."""
        self.throttle = 1

    def brake(self):
        """Demande un freinage, puis la marche arriere."""
        self.throttle = -1

    def turn(self, direction):
        """Commande le braquage : gauche (-1) ou droite (+1)."""
        self.steering = max(-1, min(1, direction))

    def reset_controls(self):
        """Remet les commandes au neutre a chaque cycle de simulation."""
        self.throttle = 0
        self.steering = 0

    def update_position(self, dt):
        """Delegue le calcul du deplacement au moteur physique."""
        self.physics.update(self, dt)

    def build_sprite(self):
        """Dessine une voiture simple avec roues et pare-brise."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)

        # Quatre roues autour de la carrosserie.
        for x in (0, CAR_WIDTH - 6):
            for y in (9, CAR_HEIGHT - 19):
                pygame.draw.rect(surf, (20, 24, 30), (x, y, 6, 12))

        body = (3, 1, CAR_WIDTH - 6, CAR_HEIGHT - 2)
        pygame.draw.rect(surf, self.color, body, border_radius=5)
        pygame.draw.rect(surf, (25, 31, 43), body, 2, border_radius=5)
        # Le pare-brise indique l'avant de la voiture.
        pygame.draw.rect(surf, (183, 219, 235),
                         (7, 9, CAR_WIDTH - 14, 12), border_radius=2)
        return surf

    def get_rotated_sprite(self):
        """Tourne le sprite autour du centre de la voiture."""
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
