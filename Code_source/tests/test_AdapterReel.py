import unittest
from unittest.mock import MagicMock
from BSKRA import AdapterReel

class TestAdapterReel(unittest.TestCase):
    def setUp(self):
        """Initialisation avant chaque test."""
        self.mock_robot = MagicMock()
        self.adapter = AdapterReel(self.mock_robot)
        self.adapter.robot.get_motor_position = MagicMock(return_value=(10, 10))
        self.adapter.robot.set_motor_dps = MagicMock()
    
    def test_get_distance_parcourue(self):
        """Test de la mise a jour de la distance parcourue."""
        self.adapter.get_distance_parcourue()
        self.assertEqual(self.adapter.distance_parcourue, 10)
    
    def test_get_angle_parcouru(self):
        """Test de la mise a jour de l'angle parcouru."""
        self.adapter.get_angle_parcouru()
        self.assertEqual(self.adapter.angle_parcouru, 0)