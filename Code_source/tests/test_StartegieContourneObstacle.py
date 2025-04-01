import unittest
from unittest.mock import MagicMock
from BSKRA import StrategieContourneObstacle

class TestStrategieContourneObstacle(unittest.TestCase):
    def setUp(self):
        self.mock_adapter = MagicMock()
        self.mock_adapter.robot = MagicMock()
        self.mock_adapter.get_dist_obstacle.return_value = 100
        self.mock_adapter.get_distance_parcourue.return_value = 0
        self.strategie_contourne = StrategieContourneObstacle(self.mock_adapter, 100, 10)

    def test_start(self):
        """Teste si start initialise correctement la stratégie."""
        self.strategie_contourne.start()
        self.assertTrue(self.strategie_contourne.actif)
        self.assertTrue(self.mock_adapter.robot.control)
        self.mock_adapter.reinit_dist.assert_called_once()

    def test_mise_a_jour(self):
        """Teste la mise à jour du déplacement et le déclenchement du contournement."""
        self.mock_adapter.get_distance_parcourue.return_value = 50
        self.strategie_contourne.start()
        self.strategie_contourne.mise_a_jour()
        self.assertEqual(self.strategie_contourne.d_parcouru, 50)

        self.mock_adapter.get_dist_obstacle.return_value = 30
        self.strategie_contourne.mise_a_jour()
        self.assertTrue(self.strategie_contourne.en_contournement)
        self.mock_adapter.set_vitesse.assert_called_with(0, 0)

    def test_arret(self):
        """Teste si arret détecte correctement la fin du déplacement."""
        self.strategie_contourne.d_parcouru = 100
        self.assertTrue(self.strategie_contourne.arret())
        self.assertFalse(self.strategie_contourne.actif)
        self.assertFalse(self.mock_adapter.robot.control)
        self.mock_adapter.stop.assert_called_once()
    
    def test_arret_non_fini(self):
        """Teste si arret retourne False tant que la distance n'est pas atteinte."""
        self.strategie_contourne.d_parcouru = 50
        self.assertFalse(self.strategie_contourne.arret())
        self.mock_adapter.stop.assert_not_called()
    
    if __name__ == '__main__':
        unittest.main()