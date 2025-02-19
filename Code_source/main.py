import math
import time
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle, Horloge
from BSKRA.simulation.Robot_CapteurDistance import Robot
from BSKRA.simulation.Simulateur import Simulateur
from BSKRA.controller.Controller import Controller
from BSKRA.interface.graph import Graph



def main():
    # Création de l'environnement, du robot et des obstacles
    while True:
        obstacles = [
            Obstacle((500, 600), 35, 'C'),
            Obstacle((800, 300), 40, 'R', 20),
            Obstacle((400, 400), 50, 'O')
        ]
        environnement = Environment(1000, 1000, obstacles)
        robot = Robot(400, 300)
        horloge = Horloge()
        print("salut")

        controller = Controller(robot, environnement, horloge)
        simulateur = Simulateur(controller)

        simulateur.update_simulation()

        Graphe = Graph(simulateur)
        Graphe.start()

    return 0

main()
