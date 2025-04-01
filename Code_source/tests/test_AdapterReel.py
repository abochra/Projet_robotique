import unittest
import math
from unittest.mock import MagicMock
from BSKRA import AdapterReel

class TestAdapterReel(unittest.TestCase):
    def setUp(self):
        """Initialisation avant chaque test."""
        self.mock_robot = MagicMock()
        self.mock_robot.WHEEL_BASE_WIDTH = 10
        self.mock_robot.WHEEL_CIRCUMFERENCE = 20
        self.adapter = AdapterReel(self.mock_robot)
        self.adapter.robot.get_motor_position = MagicMock(return_value=(10, 10))
        self.adapter.robot.set_motor_dps = MagicMock()
    
    def test_get_distance_parcourue(self):
        """Test de la mise a jour de la distance parcourue."""
        expected_distance = (10 / 360) * self.mock_robot.WHEEL_CIRCUMFERENCE
        self.assertEqual(self.adapter.get_distance_parcourue(), expected_distance)
    
    def test_get_angle_parcouru(self):
        """Test de la mise a jour de l'angle parcouru."""
        expected_angle = math.degrees(((10 / 360) * self.mock_robot.WHEEL_CIRCUMFERENCE - (10 / 360) * self.mock_robot.WHEEL_CIRCUMFERENCE) / self.mock_robot.WHEEL_BASE_WIDTH)
        self.assertAlmostEqual(self.adapter.get_angle_parcouru(), expected_angle)

    def test_tourner(self):
        """Test de la fonction tourner."""
        self.adapter.tourner(100)
        self.adapter.robot.set_motor_dps.assert_any_call(1, 100)
        self.adapter.robot.set_motor_dps.assert_any_call(2, -100)
    
    def test_stop(self):
        """Test de l'arrêt du robot."""
        self.adapter.stop()
        self.adapter.robot.set_motor_dps.assert_any_call(1, 0)
        self.adapter.robot.set_motor_dps.assert_any_call(2, 0)

    def test_set_vitesse(self):
        """Test du déplacement à une vitesse donnée."""
        self.adapter.set_vitesse(50, 50)
        self.adapter.robot.set_motor_dps.assert_any_call(1, 50)
        self.adapter.robot.set_motor_dps.assert_any_call(2, 50)
    
    def test_reinit_dist(self):
        """Test de la réinitialisation de la distance parcourue."""
        self.adapter.distance_parcourue = 20
        self.adapter.reinit_dist()
        self.assertEqual(self.adapter.distance_parcourue, 0)

    def test_reinit_angle(self):
        """Test de la réinitialisation de l'angle parcouru."""
        self.adapter.angle_parcouru = 15
        self.adapter.reinit_angle()
        self.assertEqual(self.adapter.angle_parcouru, 0)
    
    def test_reinit(self):
        """Test de la réinitialisation complète."""
        self.adapter.angle_parcouru = 15
        self.adapter.distance_parcourue = 30
        self.adapter.reinit()
        self.assertEqual(self.adapter.angle_parcouru, 0)
        self.assertEqual(self.adapter.distance_parcourue, 0)

if __name__ == "__main__":
    unittest.main()