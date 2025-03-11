import unittest
import time
from BSKRA.controller.StrategieCondition import StrategieCondition
from BSKRA.controller.StrategieBoucle import StrategieBoucle
from BSKRA.controller.StrategieAvance import StrategieAvance
from BSKRA.controller.StrategieTourne import StrategieTourne
from BSKRA.simulation.Robot_CapteurDistance import Robot
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment


class TestStrategieCondition(unittest.TestCase):
    def setUp(self):
        """Initialisation du robot et environnement"""
        self.environnement = Environment(100, 100)
        self.robot = Robot(50, 50)
        self.condition = lambda: self.robot.x < 60  # Condition : tant que le robot est à x < 60
        self.strategie = StrategieAvance(20, 300 * (1/60), self.robot,self.environnement)
        self.strategie_condition = StrategieCondition(self.robot, self.strategie, self.condition)

    
if __name__ == '__main__':
    unittest.main()
