import unittest 
import math
from time import sleep

from simulation import Robot, Environment

class TestRobot(unittest.TestCase):
    def setUp(self):
        """Initialisation de l'environnement et du robot
        """
        self.robot = Robot(0,0) # Position initiale du robot,
        self.environnement = Environment(10,10) # Environnement de 1000x1000 sans obstacles
    
    def test_initial_position(self):
        """Vérifie la position initiale du robot
        """
        self.assertEqual(self.robot.x, 0)
        self.assertEqual(self.robot.y, 0)

    def test_aller_en_avant(self):
        """Test si le robot se déplace correctement
        """
        # On déplace le robot en avant avec une vitesse arbitraire
        self.robot.set_vitesse_roues(5, 5)
        self.robot.aller_en_avant(self.env)  # Déplacement d'une petite étape
        self.assertAlmostEqual(self.robot.x, 5 * math.cos(math.radians(self.robot.orientation)))
        self.assertAlmostEqual(self.robot.y, -5 * math.sin(math.radians(self.robot.orientation)))
    
    def test_bouge_pas_si_lim(self):
        """Test si le robot ne se déplace pas en dehors des limites"""
        initial_x, initial_y = self.robot.x, self.robot.y

        # Essayer de déplacer le robot hors des limites
        self.robot.x = 9  # Position proche du bord
        self.robot.y = 9  # Position proche du bord
        self.robot.set_vitesse_roues(10, 10)  # Vitesse assez rapide pour dépasser les limites

        self.robot.aller_en_avant(self.env)  # Essayer de se déplacer
        self.assertEqual(self.robot.x, initial_x)  # La position x ne devrait pas avoir changé
        self.assertEqual(self.robot.y, initial_y)  # La position y ne devrait pas avoir changé

    def test_bouge_pas_si_obs(self):
        """Test si le robot détecte une collision avec un obstacle"""
        # Ajouter un obstacle dans l'environnement
        obstacle = {'categorie': 'C', 'centre': (5, 5), 'cote': 1}  # Exemple d'obstacle carré
        self.env.liste_obs.append(obstacle)

        initial_x, initial_y = self.robot.x, self.robot.y

        # Déplacer le robot vers l'obstacle
        self.robot.x = 4
        self.robot.y = 4
        self.robot.set_vitesse_roues(10, 10)

        self.robot.aller_en_avant(self.env)  # Tenter de se déplacer
        self.assertEqual(self.robot.x, initial_x)  # La position x ne devrait pas changer
        self.assertEqual(self.robot.y, initial_y)  # La position y ne devrait pas changer

if __name__ == '__main__':
    unittest.main()