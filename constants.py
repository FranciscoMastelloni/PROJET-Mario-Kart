# Kart-Engine v2.3
"""Dimensions, couleurs et constantes de mouvement du projet."""

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_WIDTH = 30
CAR_HEIGHT = 50

# Unites : pixels, secondes et degres.
CAR_ACCELERATION = 265.0       # pixels/s2, marche avant
CAR_BRAKING = 345.0            # pixels/s2, freinage et marche arriere
CAR_MAX_SPEED = 335.0          # pixels/s
CAR_MAX_REVERSE_SPEED = 150.0  # pixels/s
CAR_TURN_SPEED = 165.0         # degres/s a vitesse suffisante
CAR_TURN_REFERENCE = 95.0      # pixels/s : vitesse donnant un braquage maximal
CAR_ROLLING_RESISTANCE = 0.35  # s^-1
CAR_AIR_DRAG = 0.0015          # pixels^-1


class GameState:
    """Etats possibles de l'interface du jeu."""

    MENU = "menu"
    RACING = "racing"


# Couleurs partagees par le menu, la piste et le tableau de bord.
COLOR_BG = (15, 20, 32)
COLOR_TEXT = (242, 246, 252)
COLOR_ACCENT = (248, 193, 75)
COLOR_PANEL = (30, 40, 57)
COLOR_PANEL_BORDER = (87, 103, 126)
COLOR_MUTED = (177, 190, 205)
COLOR_GOOD = (132, 217, 166)
COLOR_WARNING = (255, 184, 84)

COLOR_PLAYER_1 = (226, 70, 75)
COLOR_PLAYER_2 = (65, 143, 246)
