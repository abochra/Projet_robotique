import math
import time
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle, Horloge
from BSKRA.simulation.Robot_CapteurDistance import Robot
from BSKRA.simulation.Simulateur import Simulateur
from BSKRA.controller.Controller import Controller
#from BSKRA.interface.graph import Graph



def main():
    # Création de l'environnement, du robot et des obstacles
    obstacles = [
        Obstacle((500, 600), 35, 'C'),
        Obstacle((800, 300), 40, 'R', 20),
        Obstacle((400, 400), 50, 'O')
    ]
    environnement = Environment(1000, 1000, obstacles)
    robot = Robot(400, 300)
    horloge = Horloge()
    

    # Variables de contrôle
    movement_speed = 200   # en cm/s
    rotation_speed = 10    # en degrés
    vitesseG = 1           # état de la roue gauche (1 = active, 0 = arrêt)
    vitesseD = 1           # état de la roue droite


    controller = Controller(robot, environnement, horloge, vitesseG, vitesseD, movement_speed, rotation_speed)
    simulateur = Simulateur(controller)

    '''
    graph = Graph(simulateur)
    graph.start()
    '''
    return 0

if __name__ == "__main__":
    main()
