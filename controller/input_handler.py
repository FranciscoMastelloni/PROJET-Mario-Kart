# Kart-Engine v2.3
"""Association des touches du clavier aux commandes des joueurs."""

import pygame


class InputHandler:
    """Associe les touches appuyees aux actions de chaque joueur."""

    MAPPING = {
        1: {
            "accelerate": (pygame.K_z, pygame.K_w),
            "brake": (pygame.K_s,),
            "left": (pygame.K_q, pygame.K_a),
            "right": (pygame.K_d,),
        },
        2: {
            "accelerate": (pygame.K_UP,),
            "brake": (pygame.K_DOWN,),
            "left": (pygame.K_LEFT,),
            "right": (pygame.K_RIGHT,),
        },
    }

    def get_inputs(self, player_id):
        """Renvoie un booleen pour chaque commande du joueur."""
        keys = pygame.key.get_pressed()
        commands = {}
        for action in self.MAPPING[player_id]:
            commands[action] = False
            for key in self.MAPPING[player_id][action]:
                if keys[key]:
                    commands[action] = True
                    break
        return commands
