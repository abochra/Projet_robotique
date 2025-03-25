import unittest
from unittest.mock import MagicMock
from BSKRA import Controller, StrategieAvance, StrategieArretOb

class TestController(unittest.TestCase):

    def setUp(self):
        """Initialisation du contrôleur et des stratégies avant chaque test."""
        self.mock_adapter = MagicMock()
        self.strategie1 = StrategieAvance(distance=100, adapter=self.mock_adapter, vitesse=50)
        self.strategie2 = StrategieArretOb(adapter=self.mock_adapter, d_arret=45)

        self.controller = Controller([self.strategie1, self.strategie2])
    
    def test_initialisation(self):
        """Test l'initialisation du contrôleur."""
        self.assertTrue(self.controller.actif)
        self.assertEqual(len(self.controller.strategie), 2)
        self.assertEqual(self.controller.comd_cour, 0)

    def test_arret(self):
        """Test l'arrêt du contrôleur."""
        self.controller.comd_cour = len(self.controller.strategie)
        self.assertTrue(self.controller.arret())

        self.controller.comd_cour = 0
        self.assertFalse(self.controller.arret())