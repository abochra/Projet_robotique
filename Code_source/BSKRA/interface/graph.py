import pygame
from .fonctions_affichage import tracer_carre_sur_interface, update
from ...BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle, Horloge
from ...BSKRA.simulation.Robot_CapteurDistance import Robot
from ...BSKRA.simulation.Simulateur import Simulateur
from ...BSKRA.controller.Controller import Controller

class Graph:
    def __init__(self, simulateur):
        self.simulateur = simulateur
        self.controller = self.simulateur.controller
    def start(self):
        pygame.init()

        # Initialisation de la fenêtre
        screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        pygame.display.set_caption("Simulation de Robot")

        print("Pygame initialized and window created.")

        # Create environment, robot, and obstacles
        obstacles = [
            Obstacle((500, 600), 35, 'C'),
            Obstacle((800, 300), 40, 'R', 20),
            Obstacle((400, 400), 50, 'O')
        ]
        environnement = Environment(1000, 1000, obstacles)
        robot = Robot(400, 300)
        horloge = Horloge()

        # Update robot speeds
        robot.vitesse_roue_gauche = controller.robot.vitesse_roue_gauche
        robot.vitesse_roue_droite = controller.robot.vitesse_roue_droite

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            
            print("Processing events...")

            # Update the current strategy
            self.controller.step()  # Call the step method to update the strategy

            new_x, new_y = self.controller.robot.calcule_new_coor()
            print(f"New coordinates: ({new_x}, {new_y})")
            
            # verifier si le robot peut aller en avant
            if not self.controller.environnement.hors_limite(new_x, new_y) and self.controller.environnement.obstacle_trouve(new_x, new_y) == 0:
                self.controller.robot.aller_en_avant()
                print("Robot moved forward.")

            keys = pygame.key.get_pressed()
            # Gestion des mouvements
            if keys[pygame.K_c]:
                self.controller.tracer_carre(100)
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

            update(screen, controller.environnement, controller.robot, horloge)  # Appeler la fonction update


        pygame.quit()
        print("Pygame quit.")
