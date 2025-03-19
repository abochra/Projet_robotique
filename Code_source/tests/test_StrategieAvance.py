import unittest
from BSKRA import Controller, Robot, Environment, Horloge, StrategieAvance
class MockAdapter:
    def __init__(self):
        self.robot = MockRobot()
        self.distance_parcourue = 0
        self.environment = MockEnvironment()
        
    def reinit(self):
        self.distance_parcourue = 0
        
    def set_vitesse(self, v1, v2):
        self.vitesse_gauche = v1
        self.vitesse_droite = v2
        
    def avancer(self):
        self.distance_parcourue += 1
        
    def stop(self):
        self.vitesse_gauche = 0
        self.vitesse_droite = 0
        
    def reinit_dist(self):
        self.distance_parcourue = 0

class MockRobot:
    def __init__(self):
        self.control = False

class MockEnvironment:
    def __init__(self):
        self.obstacle_present = False
        
    def detecter_approche_obstacle(self, robot, distance):
        return self.obstacle_present

class TestStrategieAvance(unittest.TestCase):
    def setUp(self):
        self.adapter = MockAdapter()
        self.strategie = StrategieAvance(distance=5, adapter=self.adapter, vitesse=2)
        
    def test_init(self):
        self.assertFalse(self.strategie.actif)
        self.assertEqual(self.strategie.distance, 5)
        self.assertEqual(self.strategie.d_parcouru, 0)
        self.assertEqual(self.strategie.vitesse, 2)
        
    def test_start(self):
        self.strategie.start()
        self.assertTrue(self.strategie.adapter.robot.control)
        self.assertEqual(self.strategie.d_parcouru, 0)
        
    def test_mise_a_jour_normal(self):
        self.strategie.start()
        self.strategie.mise_a_jour()
        self.assertEqual(self.strategie.adapter.vitesse_gauche, 2)
        self.assertEqual(self.strategie.adapter.vitesse_droite, 2)
        self.assertEqual(self.strategie.adapter.distance_parcourue, 1)
        
    def test_arret_distance_atteinte(self):
        self.strategie.start()
        self.adapter.distance_parcourue = 6
        self.assertTrue(self.strategie.arret())
        self.assertFalse(self.strategie.adapter.robot.control)
        
    def test_arret_avec_obstacle(self):
        self.strategie.start()
        self.adapter.environment.obstacle_present = True
        self.assertTrue(self.strategie.arret())
        self.assertFalse(self.strategie.adapter.robot.control)

if __name__ == '__main__':
    unittest.main()