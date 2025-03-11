import time
from ..controller import Controller


class Simulateur:
    def __init__(self, robot, controller,horloge):
        """
        Initialise la simulation avec un controleur.
        :controller: Instance du Controller qui gere le robot et l'environnement.
        """
        self.controller = controller
        self.robot = robot

    def update_robot(self):
        """
        Met a jour la position du robot dans l'environnement
        """
        print(f"Position du robot: x = {self.robot.x}, y = {self.robot.y}, orientation = {self.robot.orientation}")
    
    def run(self):
        """Boucle infinie de simulation."""
        while self.controller.actif:
            print("Mise à jour de la simulation...")
            self.controller.update()
            self.update_robot()

            if self.controller.arret():
                print("Le robot a terminé toutes les commandes. Fin de la simulation.")
                break

            time.sleep(0.1)
        
        