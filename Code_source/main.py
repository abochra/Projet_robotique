import pygame
import math
import time
from BSKRA.simulation import Environment, Obstacle, Horloge
from BSKRA.simulation import Robot
from BSKRA.simulation import Simulateur
from BSKRA.controller import Controller
from BSKRA.controller.Controller_StrategiesMouvements import StrategieAvance
from BSKRA.controller.Controller_StrategiesMouvements import StrategieTourne
from BSKRA.controller.Controller_StrategiesMouvements import StrategieArretOb
from BSKRA.interface import update
from BSKRA.interface import graph

# Création de l'environnement, du robot et des obstacles
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((570, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environnement = Environment(1000, 1000, obstacles)
robot = Robot(400, 300)
horloge = Horloge()
strategies = [
    StrategieAvance(10, 5, robot,environnement),
    StrategieTourne(90,10,robot),
    StrategieArretOb(20,5,robot,environnement)
]

# Création du contrôleur avec la liste de stratégies
controller = Controller(strategies)


simulation = Simulateur(robot,controller,horloge)

simulation.run()