from ..controller.Controller import Controller


class Simulateur:
    def __init__(self, controller):
        """
        Initialise la simulation avec un controleur.
        :controller: Instance du Controller qui gere le robot et l'environnement.
        """
        self.controller = controller

    def update_robot(self):
        """
        Met a jour la position du robot dans l'environnement
        """
        self.controller.robot.mise_a_jour_position(self.controller.environnement)
    
