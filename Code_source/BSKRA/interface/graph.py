import pygame
from ..simulation.Environment_Obstacle_Horloge import Environment, Obstacle, Horloge
from ..simulation.Robot_CapteurDistance import Robot
from ..simulation.Simulateur import Simulateur
from ..controller.Controller import Controller
from .fonctions_affichage import update


class Graph:
    def __init__(self, simulateur):
        self.simulateur = simulateur
        self.controller = self.simulateur.controller
    def start(self):
        pygame.init()

        # Initialisation de la fenêtre
        screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        pygame.display.set_caption("Simulation de Robot")

        running = True
        movement_speed = 300
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            keys = pygame.key.get_pressed()
            # Gestion des mouvements
            if keys[pygame.K_c]:
                #self.controller.tracer_carre(100)
                print("Tracing square on interface.")

            # Modification de la vitesse de la roue gauche
            if keys[pygame.K_a]:
                pygame.time.delay(100) #pour améliorer la précision 
                if controller.robot.vitesse_roue_gauche == 0:
                    controller.robot.vitesse_roue_gauche = movement_speed * (1 / 60)
                    print("Left wheel speed set.")
                else:
                    controller.robot.vitesse_roue_gauche = 0
                    print("Left wheel speed stopped.")

            # Modification de la vitesse de la roue droite
            if keys[pygame.K_z]:
                pygame.time.delay(100) #pour améliorer la pécision 
                if controller.robot.vitesse_roue_droite == 0:
                    controller.robot.vitesse_roue_droite = movement_speed * (1 / 60)
                    print("Right wheel speed set.")
                else:
                    controller.robot.vitesse_roue_droite = 0
                    print("Right wheel speed stopped.")

            if keys[pygame.K_q]:
                running = False

            update(screen, self.controller.environnement, self.controller.robot, self.controller.horloge)  # Appeler la fonction update


        pygame.quit()
        print("Pygame quit.")
