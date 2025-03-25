import unittest
from BSKRA.simulation.Robot_CapteurDistance import Robot, CapteurDistance
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle

class TestCapteurDistance(unittest.TestCase):
    def setUp(self):
        self.robot = Robot(0, 0)
        self.sensor = CapteurDistance(self.robot)
        self.env = Environment(largeur=1000, longueur=1000)

    def test_detecter_obstacle(self):
        obstacle = Obstacle(centre=(10, 0), cote=5, categorie='C')
        self.env.liste_obs.append(obstacle)
        obs_x, obs_y, distance = self.sensor.detecter_obstacle(self.env, max_distance=20, step=1)
        self.assertEqual((obs_x, obs_y), (10, 0))
        self.assertEqual(distance, 10)

if __name__ == '__main__':
    unittest.main()