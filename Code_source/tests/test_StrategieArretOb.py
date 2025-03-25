import unittest
from unittest.mock import MagicMock
from BSKRA import StrategieArretOb


class TestStrategieArretOb(unittest.TestCase):
    def setUp(self):
        """Initialisation de la stratégie d'arrêt devant un obstacle."""
        self.mock_adapter = MagicMock()
        self.mock_adapter.environment.detecter_approche_obstacle = MagicMock(return_value=50)
        self.strategie = StrategieArretOb(adapter=self.mock_adapter, d_arret=45)

    def test_start(self):
        """Test le démarrage de la stratégie d'arrêt à un obstacle."""
        self.strategie.start()
        self.mock_adapter.reinit.assert_called()


    def test_arret(self):
        """Test l'arrêt de la stratégie d'arrêt devant un obstacle."""
        self.mock_adapter.environment.detecter_approche_obstacle.return_value = 30
        self.assertTrue(self.strategie.arret())

