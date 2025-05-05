from ursina import *
from BSKRA.interface.fonctions_affichage2D import affichage_obstacle_sur_interface  # on réutilise la logique obstacle
import time

class Simulation3D:
    def __init__(self, obstacles, robot, environnement, horloge):
        self.app = Ursina()
        self.obstacles = obstacles
        self.robot = robot
        self.environnement = environnement
        self.horloge = horloge

        window.title = 'Simulation 3D de Robot'
        window.borderless = False
        window.fullscreen = False

        camera.position = (0, 15, -30)
        camera.rotation_x = 30

        self.robot3D = Entity(model='cube', color=color.azure, scale=(1, 1, 1), position=self.get_robot_position())
        self.ground = Entity(model='plane', color=color.white33, scale=50, collider='box')

        # Affichage des obstacles 3D basiques
        for obs in self.obstacles:
            x, y = obs.centre
            if obs.categorie == 'C':
                Entity(model='cube', color=color.green, scale=(obs.cote/50, 1, obs.cote/50), position=(x/50, 0.5, y/50))
            elif obs.categorie == 'O':
                Entity(model='sphere', color=color.green, scale=obs.cote/25, position=(x/50, 0.5, y/50))
            elif obs.categorie == 'R':
                Entity(model='cube', color=color.green,
                       scale=(obs.cote/50, 1, obs.cote_r/50), position=(x/50, 0.5, y/50))
