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