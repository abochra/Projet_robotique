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
