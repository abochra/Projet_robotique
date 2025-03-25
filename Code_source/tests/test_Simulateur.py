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

    def test_run(self):
        """Verifie si la simulation s'arrete bien quand le controleur indique arret"""
        self.mock_controller.arret.side_effect = [False, True]

        with unittest.mock.patch("builtins.print") as mock_print:
            with unittest.mock.patch("time.sleep", return_value=None): 
                self.simulateur.run()

            # Verifie que la mise a jour et l'affichage de la position
            self.mock_controller.update.assert_called()
            mock_print.assert_any_call("Mise a jour de la simulation...")
            mock_print.assert_any_call("Le robot a termine toutes les commandes. Fin de la simulation.")

    if __name__ == "__main__":
        unittest.main()
