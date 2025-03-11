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
    
    def update_environnement(self):
        # Verification si le robot est hors des limites
        if self.controller.environnement.hors_limite(self.controller.robot.x, self.controller.robot.y):
            print("Le robot est hors des limites de l'environnement")
            
            self.controller.robot.set_vitesse_roues(0, 0)  # arreter le robot
            return 1
        if self.controller.environnement.obstacle_trouve(self.controller.robot.x,self.controller.robot.y):
            print(f"obstacle est trouve")
            self.controller.robot.set_vitesse_roues(0, 0)  # arreter le robot
            return 1
                
        return 0
    def update_simulation(self):
        test=self.update_environnement()
        if test==0:
            self.update_robot()
        
        