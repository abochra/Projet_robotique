import unittest
from BSKRA import MockupRobot

class TestMockupRobot(unittest.TestCase):

    def setUp(self):
        """Initialisation d'un MockupRobot avant chaque test."""
        self.robot = MockupRobot()
    
    def test_get_voltage(self):
        """Vérifie que la tension de la batterie est correcte."""
        voltage = self.robot.get_voltage()
        self.assertEqual(voltage, 12.0)

    def test_get_distance(self):
        """Vérifie que la distance mesurée est correcte."""
        distance = self.robot.get_distance()
        self.assertEqual(distance, 100.0)

    def test_get_motor_position(self):
        """Vérifie que la position initiale des moteurs est [0, 0]."""
        position = self.robot.get_motor_position()
        self.assertEqual(position, [0, 0])

    def test_set_motor_dps(self):
        """Vérifie que la mise à jour de la vitesse des moteurs affecte leur position."""
        self.robot.set_motor_dps("left", 100)
        self.robot.set_motor_dps("right", 50)
        position = self.robot.get_motor_position()
        self.assertEqual(position, [10, 5])

    def test_offset_motor_encoder(self):
        """Vérifie que l'offset du moteur est bien appliqué (simulation uniquement)."""
        self.robot.offset_motor_encoder("left", 5)
        self.robot.offset_motor_encoder("right", -5)
        # Pas de vérification directe car offset non stocké, mais on s'assure que l'appel fonctionne

    def test_set_led(self):
        """Teste si la fonction set_led fonctionne sans erreur."""
        self.robot.set_led("left", 255, 0, 0)  # Rouge
        self.robot.set_led("right", 0, 255, 0)  # Vert
    
    def test_servo_rotate(self):
        """Teste la rotation du servo sans erreur."""
        self.robot.servo_rotate(1, 90)  # Rotation de 90 degrés

if __name__ == '__main__':
    unittest.main()