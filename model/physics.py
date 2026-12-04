# Kart-Engine v2.3
"""Modele cinematique 2D avec vitesse vectorielle et glissement lateral."""

import math

from constants import (
    CAR_ACCELERATION,
    CAR_AIR_DRAG,
    CAR_BRAKING,
    CAR_MAX_REVERSE_SPEED,
    CAR_MAX_SPEED,
    CAR_ROLLING_RESISTANCE,
    CAR_TURN_REFERENCE,
    CAR_TURN_SPEED,
)

# Echelle globale du coefficient d'adherence.
GRIP_SCALE = 0.87

# Parametres d'adherence et de glissement pour une surface uniforme.
ROAD_GRIP = 5.0  # correction du glissement lateral (s^-1)
DRIFT_GRIP_RATIO = 0.22
DRIFT_FRICTION = 0.9  # freinage additionnel pendant le derapage (s^-1)
DRIFT_START_RATIO = 0.23  # rapport entre vitesse laterale et longitudinale
DRIFT_END_RATIO = 0.12
DRIFT_START_SPEED = 85.0  # pixels/s
DRIFT_END_SPEED = 45.0


class CarPhysics:
    """Integre les equations de mouvement a chaque pas de simulation."""

    def update(self, car, dt):
        """Fait evoluer la voiture pendant ``dt`` secondes.

        Le calcul utilise les champs x, y, vx, vy, angle, throttle,
        steering, is_drifting et slip_ratio de la voiture.
        L'angle est mesure dans le sens horaire depuis le haut de l'ecran.
        """
        if dt <= 0:
            return
        dt = min(dt, 0.05)  # Borne le pas apres un ralentissement du jeu.

        # Projection de la vitesse sur la direction actuelle de la voiture.
        a = car.angle * math.pi / 180.0
        fx, fy = math.sin(a), -math.cos(a)  # direction vers l'avant de la voiture
        forward_speed = car.vx * fx + car.vy * fy
        speed = math.sqrt(car.vx ** 2 + car.vy ** 2)

        # Braquage proportionnel a la vitesse ; sens inverse en marche arriere.
        if abs(forward_speed) >= 4.0:
            direction = 1.0 if forward_speed > 0 else -1.0
        elif car.throttle != 0:
            direction = car.throttle
        else:
            direction = 0.0
        steer_factor = min(1.0, speed / CAR_TURN_REFERENCE)
        car.angle = (
            car.angle + car.steering * direction * CAR_TURN_SPEED
            * steer_factor * dt
        ) % 360.0

        # Accelerer ou freiner dans l'axe de la nouvelle orientation.
        a = car.angle * math.pi / 180.0
        fx, fy = math.sin(a), -math.cos(a)
        acceleration = CAR_ACCELERATION if car.throttle > 0 else CAR_BRAKING
        car.vx += fx * acceleration * car.throttle * dt
        car.vy += fy * acceleration * car.throttle * dt

        # Resistance au roulement et resistance de l'air.
        speed = math.sqrt(car.vx ** 2 + car.vy ** 2)
        damping = max(
            0.0, 1.0 - (CAR_ROLLING_RESISTANCE + CAR_AIR_DRAG * speed) * dt
        )
        car.vx *= damping
        car.vy *= damping

        # Decomposition de la vitesse dans le repere de la voiture.
        rx, ry = math.cos(a), math.sin(a)  # vecteur vers la droite de la voiture
        longitudinal = car.vx * fx + car.vy * fy
        lateral = car.vx * rx + car.vy * ry
        speed = math.sqrt(car.vx ** 2 + car.vy ** 2)
        car.slip_ratio = abs(lateral) / (abs(longitudinal) + 1.0)

        # Deux seuils eviteront les changements d'etat trop frequents.
        if car.is_drifting:
            if speed < DRIFT_END_SPEED or car.slip_ratio < DRIFT_END_RATIO:
                car.is_drifting = False
        elif speed > DRIFT_START_SPEED and car.slip_ratio > DRIFT_START_RATIO:
            car.is_drifting = True

        # Correction laterale reduite lorsque la voiture derape.
        grip = ROAD_GRIP * GRIP_SCALE
        if car.is_drifting:
            grip *= DRIFT_GRIP_RATIO
        correction = min(1.0, grip * dt)
        car.vx -= lateral * rx * correction
        car.vy -= lateral * ry * correction

        # Frottement additionnel lorsqu'une voiture glisse.
        if car.is_drifting:
            drift_damping = max(0.0, 1.0 - DRIFT_FRICTION * dt)
            car.vx *= drift_damping
            car.vy *= drift_damping

        # Limite la vitesse longitudinale sans supprimer le glissement lateral.
        longitudinal = car.vx * fx + car.vy * fy
        limited = max(-CAR_MAX_REVERSE_SPEED, min(CAR_MAX_SPEED, longitudinal))
        excess = longitudinal - limited
        if excess != 0:
            car.vx -= excess * fx
            car.vy -= excess * fy

        # Plafond sur la norme du vecteur vitesse.
        speed = math.sqrt(car.vx ** 2 + car.vy ** 2)
        if speed > CAR_MAX_SPEED * 1.1:
            factor = CAR_MAX_SPEED * 1.1 / speed
            car.vx *= factor
            car.vy *= factor

        car.x += car.vx * dt
        car.y += car.vy * dt
        car.speed = car.vx * fx + car.vy * fy
