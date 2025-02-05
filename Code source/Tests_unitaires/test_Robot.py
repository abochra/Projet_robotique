import unittest 
import math
from time import sleep
from math import isclose

from ..simulation import Robot, Environment, Obstacle

# python -m "Code source.Tests_unitaires.test_Robot"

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
        self.assertEqual(self.robot.orientation, 0)
        self.assertEqual(self.robot.vitesse_roue_gauche, 300 * (1/60))  # 5 cm/s
        self.assertEqual(self.robot.vitesse_roue_droite, 300 * (1/60))  # 5 cm/s
        self.assertEqual(self.robot.ecart_roue, 5)
        self.assertEqual(self.robot.rayon_roue, 1)

    def test_calculer_vitesse(self):
        """Vérifie le calcul de la vitesse linéaire et angulaire du robot."""
        self.robot.set_vitesse_roues(300 * (1/60), 300 * (1/60))  # Vitesse égale des deux roues
        vitesse_lineaire, vitesse_angulaire = self.robot.calculer_vitesse()

        # Avec des vitesses égales, le robot doit se déplacer droit, donc vitesse angulaire devrait être 0
        self.assertEqual(vitesse_angulaire, 0)
        self.assertTrue(isclose(vitesse_lineaire, 5))  # Vitesse linéaire de 5 cm/s (vitesse de la roue)

    def test_aller_en_avant(self):
        """Vérifie le déplacement du robot en avant (en fonction des vitesses)."""
        self.robot.set_vitesse_roues(300 * (1/60), 300 * (1/60))  # Vitesse égale des deux roues
        self.robot.aller_en_avant(self.environnement)

        # Le robot doit se déplacer de 5 cm (vitesse linéaire) dans la direction de son orientation
        self.assertTrue(isclose(self.robot.x, 5))
        self.assertEqual(self.robot.y, 0)

    def test_aller_en_avant_hors_lim(self):
        """Test si le robot ne se déplace pas en dehors des limites"""

        # Essayer de déplacer le robot hors des limites
        self.robot.x = 9  # Position proche du bord
        self.robot.y = 9  # Position proche du bord

        initial_x, initial_y = self.robot.x, self.robot.y

        self.robot.set_vitesse_roues(10, 10)  # Vitesse assez rapide pour dépasser les limites

        self.robot.aller_en_avant(self.environnement)  # Essayer de se déplacer
        self.assertEqual(self.robot.x, initial_x)  # La position x ne devrait pas avoir changé
        self.assertEqual(self.robot.y, initial_y)  # La position y ne devrait pas avoir changé

    def test_aller_en_avant_obs(self):
        """Test si le robot détecte une collision avec un obstacle"""
        # Ajouter un obstacle dans l'environnement
        obstacle = {'categorie': 'C', 'centre': (5, 5), 'cote': 1}  # Exemple d'obstacle carré
        self.environnement.liste_obs.append(obstacle)

        # Déplacer le robot vers l'obstacle
        self.robot.x = 4
        self.robot.y = 4
        self.robot.set_vitesse_roues(10, 10)

        initial_x, initial_y = self.robot.x, self.robot.y

        self.robot.aller_en_avant(self.environnement)  # Tenter de se déplacer
        self.assertEqual(self.robot.x, initial_x)  # La position x ne devrait pas changer
        self.assertEqual(self.robot.y, initial_y)  # La position y ne devrait pas changer

    def test_set_vitesse_roues(self):
        """Teste la méthode de mise à jour des vitesses des roues."""
        self.robot.set_vitesse_roues(400 * (1/60), 350 * (1/60))
        self.assertEqual(self.robot.vitesse_roue_gauche, 400 * (1/60))
        self.assertEqual(self.robot.vitesse_roue_droite, 350 * (1/60))

    def test_detecter_obstacle(self):
        """Test pour la méthode detecter_obstacle"""
        # Création d'un obstacle dans l'environnement
        obstacle = Obstacle(categorie='C', centre=(5, 0), cote=2)  # Obstacle carré, placé à (5, 0)
        self.environnement.liste_obs = [obstacle]  # Ajouter l'obstacle à l'environnement

        # Définir la position du robot et son orientation
        self.robot.x = 0  # Position du robot au coin (0, 0)
        self.robot.y = 0
        self.robot.orientation = 0  # orientation vers la droite (0 degré)

        # Appel de la méthode detecter_obstacle avec une distance maximale de 10 et un pas de 1
        point_x, point_y, distance = self.robot.detecter_obstacle(self.environnement, max_distance=10, step=1)

        # L'obstacle devrait être détecté à la position (5, 0) avec une distance de 5
        self.assertEqual(distance, 5)

        self.assertEqual((point_x, point_y), (5, 0))

if __name__ == '__main__':
    unittest.main()