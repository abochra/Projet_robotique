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
        """Teste si start initialise correctement la rotation."""
        self.strategie_tourne.start()
        self.assertTrue(self.strategie_tourne.actif)
        self.assertTrue(self.mock_adapter.robot.control) # Vérifie que l'attribut control de robot a bien été modifié avec True
        self.mock_adapter.reinit_angle.assert_called_once()
        self.mock_adapter.set_vitesse.assert_called()

    def test_mise_a_jour(self):
        """Teste la mise à jour de la rotation et l'arrêt après avoir atteint l'angle."""
        self.mock_adapter.get_angle_parcouru.return_value = 45
        self.strategie_tourne.start()
        self.strategie_tourne.mise_a_jour()
        self.assertEqual(self.strategie_tourne.a_parcouru, 45)

        self.mock_adapter.get_angle_parcouru.return_value = 90
        self.strategie_tourne.mise_a_jour()
        self.mock_adapter.set_vitesse.assert_called_with(0, 0)
        self.assertFalse(self.strategie_tourne.actif)

    def test_arret(self):
        """Teste si arret détecte correctement la fin de la rotation."""
        self.mock_adapter.angle_parcouru = 90
        self.assertTrue(self.strategie_tourne.arret())
        self.assertEqual(self.mock_adapter.robot.control, False)
        self.mock_adapter.set_vitesse.assert_called_with(0, 0)
        self.mock_adapter.reinit_angle.assert_called_once()
        self.mock_adapter.stop.assert_called_once()

    def test_arret_non_fini(self):
        """Teste si arret retourne False tant que l'angle n'est pas atteint.
        """
        self.mock_adapter.angle_parcouru = 45
        self.assertFalse(self.strategie_tourne.arret())
        self.mock_adapter.stop.assert_not_called()   # Pas appelé car pas encore fini la rotation

if __name__ == '__main__':
    unittest.main()