import unittest 
from math import isclose
import time

from BSKRA import Robot, CapteurDistance


class TestRobot(unittest.TestCase):

    def setUp(self):
        # Initialisation d'un robot à chaque test
        self.robot = Robot(0, 0)
        self.robot.capteur = CapteurDistance(self.robot)  

    def test_initial_position(self):
        self.assertEqual(self.robot.x, 0)
        self.assertEqual(self.robot.y, 0)
        self.assertEqual(self.robot.orientation, 0)
        self.assertEqual(self.robot.vitesse_roue_gauche, 0)
        self.assertEqual(self.robot.vitesse_roue_droite, 0)

    def test_mettre_a_jour_etat(self):
        """Test de mise à jour de l'état après un déplacement."""
        self.robot.set_vitesse_roues(10, 10)
        x_avant, y_avant = self.robot.x, self.robot.y
        x_apres, y_apres = self.robot.mettre_a_jour_etat()
        self.assertNotEqual((x_avant, y_avant), (x_apres, y_apres))

    def test_set_vitesse_roues(self):
        self.robot.set_vitesse_roues(10, 15)
        self.assertEqual(self.robot.vitesse_roue_gauche, 10)
        self.assertEqual(self.robot.vitesse_roue_droite, 15)
    
    def test_get_motor_position(self):
        """Test de la récupération de la position des encodeurs moteurs."""
        self.robot.angle_gauche = 30
        self.robot.angle_droit = 45
        self.assertEqual(self.robot.get_motor_position(), (30, 45))

    def test_reset_encoder(self):
        """Test de la réinitialisation des encodeurs moteurs."""
        self.robot.angle_gauche = 50
        self.robot.angle_droit = 60
        self.robot.reset_encoder()
        self.assertEqual(self.robot.get_motor_position(), (0, 0))

    def test_aller_en_avant(self):
        self.robot.set_vitesse_roues(10, 10)
        x_before, y_before = self.robot.x, self.robot.y
        self.robot.aller_en_avant()
        # Vérifie que le robot a avancé
        self.assertNotEqual((self.robot.x, self.robot.y), (x_before, y_before))

    def test_compteur_de_vitesse(self):
        ancienne_position = (0, 0)
        ancien_temps = 9999
        self.robot.x = 1
        self.robot.y = 1
        vitesse = self.robot.compteur_de_vitesse(ancienne_position, ancien_temps)
        self.assertTrue(vitesse > 0)


if __name__ == '__main__':
    unittest.main()