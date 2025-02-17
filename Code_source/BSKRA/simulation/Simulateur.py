from ..simulation import Robot, Environment, Obstacle, Horloge

class Simulateur:
    def __init__(self, robot, environnement, horloge, fps=60):
        self.fps = fps
        self.environnement = environnement
        self.robot = robot
        self.horloge = horloge

    def update_robot(self):
        if not self.environnement.detecter_approche_obstacle(self.robot):
            self.robot.aller_en_avant() #ca peut changer apres finalisation de classe Controller
    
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

