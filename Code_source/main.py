import threading
import pygame
import math
import time
from BSKRA.simulation import Environment, Obstacle, Horloge, Robot, Simulateur
from BSKRA.controller import Controller
from BSKRA.controller import StrategieBoucle, StrategieSeq
from BSKRA.controller.Controller_StrategiesMouvements import StrategieAvance, StrategieTourne, StrategieArretOb
from BSKRA.interface.fonctions_affichage import update  # Import depuis fonctions_affichage

# Création de l'environnement, du robot et des obstacles
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((570, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environnement = Environment(1000, 1000, obstacles)
robot = Robot(400, 300)
horloge = Horloge()
#StrategieTraceCarre = StrategieBoucle([StrategieSeq([StrategieAvance(30, 10, robot, environnement), StrategieTourne(90, 30, robot)], robot)], 4)
strategies = [
    StrategieAvance(15, 5, robot, environnement),
    StrategieTourne(90, 15, robot),#plus on augmente dps le plus on peut avoir une marge d'erreur dans l'orintation de robot apres tourner
    StrategieAvance(15, 5, robot, environnement),
    StrategieTourne(90, 15, robot),
    StrategieAvance(15, 5, robot, environnement),
    StrategieTourne(90, 15, robot),
    StrategieAvance(15, 5, robot, environnement),
    StrategieTourne(90, 15, robot),
    StrategieAvance(15, 5, robot, environnement),
    #StrategieTraceCarre,
    StrategieArretOb(20, 5, robot, environnement)
]

# Création du contrôleur avec la liste de stratégies
controller = Controller(strategies)
simulation = Simulateur(robot, controller, horloge)

# Initialisation de Pygame et de l'affichage
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Simulation Robotique")

def run_simulation():
    simulation.run()

# Exécuter la simulation dans un thread séparé
sim_thread = threading.Thread(target=run_simulation, daemon=True)
sim_thread.start()

clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Utiliser la fonction update du module fonctions_affichage
    update(screen, environnement, robot, horloge)
    
    clock.tick(60)

pygame.quit()