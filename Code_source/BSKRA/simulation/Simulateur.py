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
    
    def update_environnement(self):
        # Verification si le robot est hors des limites
        if self.controller.environnement.hors_limite(self.controller.robot.x, self.controller.robot.y):
            print("Le robot est hors des limites de l'environnement")
            
            self.controller.robot.set_vitesse_roues(0, 0)  # arreter le robot
        
        # Verification de collision avec les obstacles
        for obs in self.controller.environnement.liste_obs:
            if self.controller.environnement.est_dans_objet(obs, self.controller.robot.x, self.controller.robot.y):
                print("Collision !")
                
                self.controller.robot.set_vitesse_roues(0, 0)  # arreter le robot
    
    def update_simulation(self):
        self.update_robot
        self.update_environnement