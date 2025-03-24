import unittest
from unittest.mock import MagicMock
from BSKRA import StrategieTourne

class TestStrategieTourne(unittest.TestCase):
    def setUp(self):
        self.mock_adapter = MagicMock()
        self.mock_adapter.robot = MagicMock()
        self.mock_adapter.angle_parcouru = 0
        self.strategie_tourne = StrategieTourne(90, self.mock_adapter)

    def test_start(self):
        """Test si start initialise correctement la rotation."""
        self.strategie_tourne.start()
        self.mock_adapter.robot.__setattr__.assert_called_with('control', True)  # Vérifie que l'attribut control de robot a bien été modifié avec True
        self.mock_adapter.reinit.assert_called_once()