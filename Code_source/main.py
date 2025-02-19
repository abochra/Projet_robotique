import pygame
import math
import time
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle, Horloge
from BSKRA.simulation.Robot_CapteurDistance import Robot
from BSKRA.simulation.Simulateur import Simulateur
from BSKRA.controller.Controller import Controller
from BSKRA.interface.fonctions_affichage import update

# Création de l'environnement, du robot et des obstacles
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((800, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environnement = Environment(1000, 1000, obstacles)
robot = Robot(400, 300)
horloge = Horloge()

pygame.init()
# Initialisation de la fenêtre
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Simulation de Robot")

controller = Controller(robot, environnement, horloge)
simulateur = Simulateur(controller)

movement_speed = 300
run = True
while run:
    simulateur.update_simulation()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    # Gestion des mouvements
    if keys[pygame.K_c]:
        controller.robot.x=100
        controller.robot.y=100
        controller.robot.vitesse_roue_gauche = 0
        controller.robot.vitesse_roue_droite = 0

       # print("Tracing square on interface.")

    # Modification de la vitesse de la roue gauche
    if keys[pygame.K_a]:
        pygame.time.delay(100)  # pour améliorer la précision
        if controller.robot.vitesse_roue_gauche == 0:
            controller.robot.vitesse_roue_gauche = movement_speed * (1 / 60)
        else:
            controller.robot.vitesse_roue_gauche = 0

    # Modification de la vitesse de la roue droite
    if keys[pygame.K_z]:
        pygame.time.delay(100)  # pour améliorer la précision
        if controller.robot.vitesse_roue_droite == 0:
            controller.robot.vitesse_roue_droite = movement_speed * (1 / 60)
        else:
            controller.robot.vitesse_roue_droite = 0

    if keys[pygame.K_q]:
        run = False

    update(screen, controller.environnement, controller.robot, controller.horloge)  # Appeler la fonction update
