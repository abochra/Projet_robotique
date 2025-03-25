import unittest
from obstacle import Obstacle

class TestObstacle(unittest.TestCase):
    def test_obstacle_creation(self):
        obstacle = Obstacle(5, 10)
        self.assertEqual(obstacle.x, 5)
        self.assertEqual(obstacle.y, 10)

    def test_obstacle_position(self):
        obstacle = Obstacle(5, 10)
        obstacle.set_position(15, 20)
        self.assertEqual(obstacle.x, 15)
        self.assertEqual(obstacle.y, 20)

    def test_obstacle_collision(self):
        obstacle1 = Obstacle(5, 10)
        obstacle2 = Obstacle(5, 10)
        self.assertTrue(obstacle1.collides_with(obstacle2))

if __name__ == '__main__':
    unittest.main()