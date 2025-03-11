import unittest 
import math
from BSKRA import Robot, Environment

class TestEnvironment(unittest.TestCase):
    """Classe de test unitaire pour la classe Environment"""
    def setUp(self):
        """Initialisation de l'environnement et du robot"""
        self.environnement = Environment(1000,1000)
        self.robot = Robot(300,450)    

    def test_hors_limite(self):
        """verifie si le robot depasse les limites de l'environnement"""
        self.assertEqual(self.environnement.hors_limite(self.robot.x, self.robot.y),False)
        self.robot.x = 1001
        self.assertEqual(self.environnement.hors_limite(self.robot.x, self.robot.y),True)

if __name__ == '__main__':
    unittest.main()