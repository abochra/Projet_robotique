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

    def test_get_motor_position(self):
        """Vérifie que la position initiale des moteurs est [0, 0]."""
        position = self.robot.get_motor_position()
        self.assertEqual(position, [0, 0])

    def test_set_motor_dps(self):
        """Vérifie que la mise à jour de la vitesse des moteurs affecte leur position."""
        self.robot.set_motor_dps("left", 100)
        self.robot.set_motor_dps("right", 50)
        position = self.robot.get_motor_position()
        self.assertEqual(position, [10, 5])