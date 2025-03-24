import pygame
from ..simulation import Environment, Obstacle, Horloge   
from ..simulation import Robot
from ..simulation import Simulateur
from ..controller import Controller
from .fonctions_affichage2D import update
#on fait des imports relatifs donc on ne peut pas exécuter graph.py dans le module interface mais de toute façon ce n'est pas l'utilisation qu'on en fait car on import graph dans main.py
#et lorsqu'on va exécuter le main on aura un import de graph qui va exécuter ce fichier 

#si on veut exécuter graph.py directement, on doit écrire :
# import pygame
# from BSKRA.simulation import Environment_Obstacle_Horloge as Env
# from BSKRA.simulation import Robot
# from BSKRA.simulation import Simulateur
# from BSKRA.controller import Controller
# from BSKRA.interface.fonctions_affichage import update

#et on executera avec : python -m BSKRA.interface.graph

class Graph:
    def __init__(self, simulateur):
        self.simulateur = simulateur
        self.controller = self.simulateur.controller
        self.run=True
    def start(self):
        pygame.init()

        # Initialisation de la fenêtre
        screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        pygame.display.set_caption("Simulation de Robot")

        horloge = self.controller.horloge
        movement_speed = 300
        while self.run:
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
                if self.controller.robot.vitesse_roue_gauche == 0:
                    self.controller.robot.vitesse_roue_gauche = movement_speed * (1 / 60)

                else:
                    self.controller.robot.vitesse_roue_gauche = 0


            # Modification de la vitesse de la roue droite
            if keys[pygame.K_z]:
                pygame.time.delay(100) #pour améliorer la pécision 
                if self.controller.robot.vitesse_roue_droite == 0:
                    self.controller.robot.vitesse_roue_droite = movement_speed * (1 / 60)
                else:
                    self.controller.robot.vitesse_roue_droite = 0

            if keys[pygame.K_q]:
                self.run=False

            update(screen, self.controller.environnement, self.controller.robot, self.controller.horloge)  # Appeler la fonction update
            horloge.actualiser_affichage(60)

        pygame.quit()
        print("Pygame quit.")

