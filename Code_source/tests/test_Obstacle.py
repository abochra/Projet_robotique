import unittest
from BSKRA import Robot, Environment, Obstacle

class TestObstacle(unittest.TestCase):
    def setUp(self):
        self.obstacle = Obstacle(position=(0, 0))

    def test_initial_position(self):
        self.assertEqual(self.obstacle.position, (0, 0))

    def test_move_obstacle(self):
        self.obstacle.move((1, 1))
        self.assertEqual(self.obstacle.position, (1, 1))

if __name__ == '__main__':
    unittest.main()