from ..controller.Controller import Controller


class Simulateur:
    def __init__(self, robot, environnement, horloge, fps=60):
        """
        Initialise la simulation avec un controleur.
        :controller: Instance du Controller qui gere le robot et l'environnement.
        """
        self.controller = Controller(robot, environnement, horloge, fps)

    def update_robot(self):
        """
        Met a jour la position du robot dans l'environnement
        """
        self.controller.robot.mise_a_jour_position(self.controller.environnement)
    def update_environnement(self):
        # Verification si le robot est hors des limites
        if self.environnement.hors_limite(self.robot.x, self.robot.y):
            print("Le robot est hors des limites de l'environnement")
            #action a ajouter apres finalisation de classe Controller
        
        # Verification de collision avec les obstacles
        for obs in self.environnement.liste_obs:
            if self.environnement.est_dans_objet(obs, self.robot.x, self.robot.y):
                print("Collision !")
                #action a ajouter apres finalisation de classe Controller

