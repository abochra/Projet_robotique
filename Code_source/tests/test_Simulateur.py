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

    def test_initialisation(self):
        """Verifie si le simulateur est bien initialise"""
        self.assertEqual(self.simulateur.adapter, self.mock_adapter)
        self.assertEqual(self.simulateur.controller, self.mock_controller)

    def test_update_robot(self):
        """Teste si update_robot() affiche correctement la position"""
        with unittest.mock.patch("builtins.print") as mock_print:
            self.simulateur.update_robot()
            mock_print.assert_called_with("Position du robot: x = 100, y = 50, orientation = 90")
