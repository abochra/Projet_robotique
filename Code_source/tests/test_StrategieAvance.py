from BSKRA import  Robot, Environment, StrategieAvance

import unittest
import time
import unittest
import random


class TestStrategieAvance(unittest.TestCase):
    def setUp(self):
        """Initialisation du robot, de l'environnement et de la stratégie."""
        self.environnement = Environment(100, 100)
        self.robot = Robot(50, 50)
        self.strategie = StrategieAvance(20, 300 * (1/60), self.robot, self.environnement)
    
    def test_initialisation(self):
        """Vérifie que la stratégie est bien initialisée."""
        self.assertFalse(self.strategie.actif)
        self.assertEqual(self.strategie.distance, 20)
        self.assertEqual(self.strategie.vitesse, 300 * (1/60))
        self.assertEqual(self.strategie.robot, self.robot)
    



if __name__ == '__main__':
	unittest.main()
    