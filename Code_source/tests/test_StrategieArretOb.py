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