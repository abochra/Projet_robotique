import unittest
from unittest.mock import MagicMock
from BSKRA import Simulateur
import time

class TestSimulateur(unittest.TestCase):
    def setUp(self):
        """Initialisation des mocks avant chaque test."""
        self.mock_adapter = MagicMock()
        self.mock_adapter.robot.x = 100
        self.mock_adapter.robot.y = 50
        self.mock_adapter.robot.orientation = 90

        self.mock_controller = MagicMock()
        self.mock_controller.actif = True
        self.mock_controller.arret.return_value = False

        self.simulateur = Simulateur(self.mock_adapter, self.mock_controller)