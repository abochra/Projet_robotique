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

    def test_mise_a_jour(self):
        """Test la mise à jour de la rotation et l'arrêt après avoir atteint l'angle."""
        self.mock_adapter.angle_parcouru = 45
        self.strategie_tourne.mise_a_jour()
        self.mock_adapter.tourner.assert_called_once()
        
        self.mock_adapter.angle_parcouru = 90
        self.strategie_tourne.mise_a_jour()
        self.mock_adapter.stop.assert_called_once()

    def test_arret(self):
        """Test si arret détecte correctement la fin de la rotation."""
        self.mock_adapter.angle_parcouru = 90
        self.assertTrue(self.strategie_tourne.arret())
        self.mock_adapter.robot.__setattr__.assert_called_with('control', False)
        self.mock_adapter.set_vitesse.assert_called_with(0, 0)
        self.mock_adapter.reinit_angle.assert_called_once()
        self.mock_adapter.stop.assert_called_once()