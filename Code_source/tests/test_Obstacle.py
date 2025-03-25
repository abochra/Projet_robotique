import unittest
from BSKRA.simulation.Environment_Obstacle_Horloge import Obstacle

class TestObstacle(unittest.TestCase):
    def setUp(self):
        self.obstacle = Obstacle(centre=(0, 0), cote=5, categorie='C')

    def test_initial_centre(self):
        self.assertEqual(self.obstacle.centre, (0, 0))

    def test_obstacle_categorie(self):
        self.assertEqual(self.obstacle.categorie, 'C')

    def test_obstacle_cote(self):
        self.assertEqual(self.obstacle.cote, 5)

if __name__ == '__main__':
    unittest.main()