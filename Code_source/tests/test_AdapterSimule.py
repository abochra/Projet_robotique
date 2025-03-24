
import unittest
import math
from BSKRA import Controller, Robot, Environment, Horloge, StrategieAvance, AdapterSimule

class MockRobot:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.orientation = 0
        self.vitesse_roue_gauche = 0
        self.vitesse_roue_droite = 0
        self.capteur = MockCapteur()
        
    def set_vitesse_roues(self, v_gauche, v_droite):
        self.vitesse_roue_gauche = v_gauche
        self.vitesse_roue_droite = v_droite
        
    def aller_en_avant(self):
        self.x += 1
        self.y += 1

class MockCapteur:
    def detecter_obstacle(self, env):
        return (0, 0, 10)  # x, y, distance

class MockEnvironment:
    pass

class TestAdapterSimule(unittest.TestCase):
    def setUp(self):
        self.robot = MockRobot()
        self.env = MockEnvironment()
        self.adapter = AdapterSimule(self.robot, self.env)
        
    def test_initialisation(self):
        """Test l'initialisation de l'adapter"""
        self.assertEqual(self.adapter.distance_parcourue, 0)
        self.assertEqual(self.adapter.angle_parcouru, 0)
        self.assertTrue(self.adapter.actif)
        
    def test_set_vitesse(self):
        """Test le réglage des vitesses"""
        self.adapter.set_vitesse(2, 3)
        self.assertEqual(self.robot.vitesse_roue_gauche, 2)
        self.assertEqual(self.robot.vitesse_roue_droite, 3)
        
    def test_tourner(self):
        """Test la rotation du robot"""
        self.robot.vitesse_roue_gauche = 2
        self.robot.vitesse_roue_droite = 2
        self.adapter.tourner()
        self.assertEqual(self.robot.vitesse_roue_gauche, -2)
        self.assertEqual(self.robot.vitesse_roue_droite, 2)
        
    def test_get_dist_obstacle(self):
        """Test la détection d'obstacle"""
        distance = self.adapter.get_dist_obstacle()
        self.assertEqual(distance, 10)
        
    def test_avancer(self):
        """Test l'avancement du robot"""
        position_x = self.robot.x
        position_y = self.robot.y
        self.adapter.avancer()
        self.assertEqual(self.robot.x, position_x + 1)
        self.assertEqual(self.robot.y, position_y + 1)
        
    def test_stop(self):
        """Test l'arrêt du robot"""
        self.adapter.stop()
        self.assertEqual(self.robot.vitesse_roue_gauche, 0)
        self.assertEqual(self.robot.vitesse_roue_droite, 0)
        self.assertFalse(self.adapter.actif)
        
    def test_reinit(self):
        """Test la réinitialisation"""
        self.adapter.distance_parcourue = 10
        self.adapter.angle_parcouru = 1.5
        self.adapter.reinit()
        self.assertEqual(self.adapter.distance_parcourue, 0)
        self.assertEqual(self.adapter.angle_parcouru, 0)

if __name__ == '__main__':
    unittest.main()
