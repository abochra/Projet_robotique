import unittest 
import math
from BSKRA import Controller, Robot, Environment, Horloge, StrategieAvance, AdapterSimule

class TestEnvironment(unittest.TestCase):
    """Classe de test unitaire pour la classe Environment"""
    def setUp(self):
        """Initialisation de l'environnement et du robot"""
        self.env = Environment()
        self.robot = Robot(300,450)    

    def test_hors_limite(self):
        """verifie si le robot depasse les limites de l'environnement"""
        self.assertEqual(self.env.hors_limite(self.robot.x, self.robot.y),False)
        self.robot.x = 1001
        self.assertEqual(self.env.hors_limite(self.robot.x, self.robot.y),True)

    def test_initial_state(self):
        self.assertIsNotNone(self.env)
        self.assertEqual(self.env.some_property, "default_value")  # Remplacez par une propriété réelle

    def test_update_environment(self):
        self.env.update()
        self.assertTrue(self.env.updated)  # Remplacez par une vérification réelle

if __name__ == '__main__':
    unittest.main()