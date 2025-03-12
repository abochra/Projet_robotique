import unittest
import time
from BSKRA.controller.StrategieCondition import StrategieCondition
from BSKRA.controller.StrategieAvance import StrategieAvance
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
    
    def test_condition_active(self):
        """Teste si la stratégie s'exécute tant que la condition est vraie"""
        self.robot.x = 55  # La condition doit être vraie
        self.strategie_condition.start()
        self.strategie_condition.mise_a_jour()
        self.assertTrue(self.strategie_condition.actif)
    
    def test_condition_inactive(self):
        """Teste si la stratégie ne s'exécute pas lorsque la condition est fausse"""
        self.robot.x = 65  # La condition doit être fausse
        self.strategie_condition.start()
        self.strategie_condition.mise_a_jour()
        self.assertFalse(self.strategie_condition.actif)
    
    def test_arret(self):
        """Teste l'arrêt de la stratégie lorsque la condition devient fausse"""
        self.robot.x = 65  # La condition doit être fausse
        self.strategie_condition.mise_a_jour()
        self.assertTrue(self.strategie_condition.arret())


class TestStrategieBoucle(unittest.TestCase):
    def setUp(self):
        """Initialisation du robot et de l'environnement pour tester la stratégie boucle"""
        self.robot = Robot(50, 50)
        self.environnement = Environment(100, 100)
        self.strategie = StrategieAvance(20, 300 * (1/60), self.robot, self.environnement)
        self.boucle = StrategieBoucle(self.strategie, repetitions=2)

if __name__ == '__main__':
    unittest.main()
