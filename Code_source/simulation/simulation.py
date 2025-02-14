from classes import Robot, Environment, Obstacle, Horloge

class Simulation:
    def __init__(self, robot, environnement, horloge, fps=60):
        self.fps = fps
        self.environnement = environnement
        self.robot = robot
        self.horloge = horloge
