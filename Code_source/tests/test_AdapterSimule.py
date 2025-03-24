import unittest
import time
from BSKRA import Robot, Environment
from BSKRA.simulation.AdapterSimule import AdapterSimule
class TestAdapter(unittest.TestCase):

    def setUp(self):
        """Initialisation d'un robot, d'un environnement et de l'adaptateur"""
        self.environnement = Environment(100, 100)
        self.robot = Robot(50, 50)
        self.adapter = AdapterSimule(self.robot, self.environnement, dps=0)

    def test_initialisation(self):
        """Vérifie que l'Adapter est correctement initialisé"""
        self.assertEqual(self.adapter.robot, self.robot)
        self.assertEqual(self.adapter.environment, self.environnement)
        self.assertEqual(self.adapter.rayon_roue, self.robot.rayon_roue)
        self.assertEqual(self.adapter.ecart_roue, self.robot.ecart_roue)
        self.assertEqual(self.adapter.distance_parcourue, 0)
        self.assertEqual(self.adapter.angle_parcouru, 0)

    # def test_maj_distance(self):
    #     """Teste la mise à jour de la distance parcourue"""
    #     self.robot.set_vitesse_roues(10, 10)
    #     time.sleep(0.1)
    #     self.adapter.maj_distance()
    #     self.assertGreater(self.adapter.distance_parcourue, 0)
    
    # def test_maj_angle(self):
    #     """Teste la mise à jour de l'angle parcouru"""
    #     self.robot.set_vitesse_roues(10, -10)
    #     time.sleep(0.1)
    #     self.adapter.maj_angle()
    #     self.assertNotEqual(self.adapter.angle_parcouru, 0)

    
    def test_tourner(self):
        """Teste si le robot tourne correctement via l'Adapter"""
        self.adapter.set_vitesse(15, -15)
        self.adapter.tourner()
        self.assertNotEqual(self.robot.vitesse_gauche, self.robot.vitesse_droite)

    def test_set_vitesse(self):
        """Teste la mise à jour des vitesses des roues"""
        self.adapter.set_vitesse(15, 20)
        self.assertEqual(self.robot.vitesse_gauche, 15)
        self.assertEqual(self.robot.vitesse_droite, 20)

    def test_reinit(self):
        """Teste la réinitialisation de la distance et de l'angle parcourus"""
        self.adapter.distance_parcourue = 100
        self.adapter.angle_parcouru = 45
        self.adapter.reinit()
        self.assertEqual(self.adapter.distance_parcourue, 0)
        self.assertEqual(self.adapter.angle_parcouru, 0)
    
if __name__ == '__main__':
    unittest.main()
