import unittest
from BSKRA import Robot, Environment, Obstacle, CapteurDistance

class TestCapteurDistance(unittest.TestCase):
    def setUp(self):
        self.sensor = CapteurDistance(range=10)

    def test_initial_range(self):
        self.assertEqual(self.sensor.range, 10)

    def test_detect_obstacle(self):
        obstacle_detected = self.sensor.detect_obstacle(distance=5)
        self.assertTrue(obstacle_detected)

if __name__ == '__main__':
    unittest.main()