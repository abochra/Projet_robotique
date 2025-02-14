from classes import Robot, Environment, Obstacle, Horloge

class Simulation:
    def __init__(self, robot, environnement, horloge, fps=60):
        self.fps = fps
        self.environnement = environnement
        self.robot = robot
        self.horloge = horloge

    def update_robot(self):
        if not self.environnement.detecter_approche_obstacle(self.robot):
            self.robot.aller_en_avant()
    
