import unittest
from BSKRA import MockupRobot

class TestMockupRobot(unittest.TestCase):

    def setUp(self):
        """Initialisation d'un MockupRobot avant chaque test."""
        self.robot = MockupRobot()
    
    def test_get_voltage(self):
        """Vérifie que la tension de la batterie est correcte."""
        voltage = self.robot.get_voltage()
        self.assertEqual(voltage, 12.0)

    def test_get_distance(self):
        """Vérifie que la distance mesurée est correcte."""
        distance = self.robot.get_distance()
        self.assertEqual(distance, 100.0)
        