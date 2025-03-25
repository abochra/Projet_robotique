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
    
    def test_mise_a_jour(self):
        """Test la mise à jour de la stratégie d'arrêt à un obstacle."""
        self.mock_adapter.environment.detecter_approche_obstacle.return_value = 60
        self.strategie.mise_a_jour()
        self.mock_adapter.set_vitesse.assert_not_called()

        self.mock_adapter.environment.detecter_approche_obstacle.return_value = 30
        self.strategie.mise_a_jour()
        self.mock_adapter.set_vitesse.assert_called_with(0, 0)


    def test_arret(self):
        """Test l'arrêt de la stratégie d'arrêt devant un obstacle."""
        self.mock_adapter.environment.detecter_approche_obstacle.return_value = 30
        self.assertTrue(self.strategie.arret())
        
if __name__ == '__main__':
    unittest.main()

