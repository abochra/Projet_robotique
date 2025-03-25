import unittest
from BSKRA.simulation.Robot_CapteurDistance import Robot, CapteurDistance
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle

class TestCapteurDistance(unittest.TestCase):
    def setUp(self):
        self.robot = Robot(0, 0, orientation=0)  # Orientation à 0° (vers la droite)
        self.sensor = CapteurDistance(self.robot)
        self.env = Environment(largeur=1000, longueur=1000)

    def test_detecter_obstacle(self):
        # Ajouter un obstacle carré au centre (10, 0) avec un côté de 5
        obstacle = Obstacle(centre=(10, 0), cote=5, categorie='C')
        self.env.liste_obs.append(obstacle)
        
        # Appeler la méthode de détection
        obs_x, obs_y, distance = self.sensor.detecter_obstacle(self.env, max_distance=20, step=1)
        
        # Vérifications
        self.assertAlmostEqual(obs_x, 8, delta=0.1)  # Coordonnée x détectée
        self.assertAlmostEqual(obs_y, 0, delta=0.1)  # Coordonnée y détectée
        self.assertEqual(distance, 8)  # Distance parcourue jusqu'à l'obstacle

if __name__ == '__main__':
    unittest.main()