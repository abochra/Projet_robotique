import unittest 
from math import isclose
import time

from BSKRA import Robot, Environment, Obstacle, CapteurDistance


class TestRobot(unittest.TestCase):

    def setUp(self):
        # Initialisation d'un robot à chaque test
        self.robot = Robot(0, 0)
        self.robot.capteur = CapteurDistance(self.robot)  

    def test_initial_position(self):
        self.assertEqual(self.robot.x, 0)
        self.assertEqual(self.robot.y, 0)
        self.assertEqual(self.robot.orientation, 0)

    def test_set_vitesse_roues(self):
        self.robot.set_vitesse_roues(10, 15)
        self.assertEqual(self.robot.vitesse_roue_gauche, 10)
        self.assertEqual(self.robot.vitesse_roue_droite, 15)

    def test_calculer_vitesse(self):
        self.robot.set_vitesse_roues(10, 20)
        v_lin, v_ang = self.robot.calculer_vitesse()
        # v_lin = (r * v_g + r * v_d) / 2 => (1*10 + 1*20) / 2 = 15
        # v_ang = (r * v_d - r * v_g) / ecart => (20 - 10)/0.5 = 20
        self.assertAlmostEqual(v_lin, 15)
        self.assertAlmostEqual(v_ang, 20)

    def test_calcule_new_coor(self):
        self.robot.set_vitesse_roues(10, 10)  # Robot va tout droit
        new_x, new_y = self.robot.calcule_new_coor()
        self.assertTrue(isinstance(new_x, float))
        self.assertTrue(isinstance(new_y, float))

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

    def test_mise_a_jour_distance(self):
        self.robot.mise_a_jour_distance(5)
        self.assertEqual(self.robot.distance_parcourue, 5)
        self.robot.mise_a_jour_distance(3)
        self.assertEqual(self.robot.distance_parcourue, 8)

if __name__ == '__main__':
    unittest.main()