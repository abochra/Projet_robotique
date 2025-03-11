import unittest 
from math import isclose
import time

from BSKRA import Robot, Environment, Obstacle


class TestRobot(unittest.TestCase):
    def setUp(self):
        """Initialisation de l'environnement et du robot
        """
        self.robot = Robot(50,50) # Position initiale du robot,
        self.environnement = Environment(100,100) # Environnement de 1000x1000 sans obstacles
    
    def test_initial_position(self):
        """Vérifie la position initiale du robot
        """
        self.assertEqual(self.robot.x, 50)
        self.assertEqual(self.robot.y, 50)
        self.assertEqual(self.robot.orientation, 0)
        self.assertEqual(self.robot.vitesse_roue_gauche, 300 * (1/60))  # 5 cm/s
        self.assertEqual(self.robot.vitesse_roue_droite, 300 * (1/60))  # 5 cm/s
        self.assertEqual(self.robot.ecart_roue, 0.5)
        self.assertEqual(self.robot.rayon_roue, 1)
        self.assertIsNotNone(self.robot.capteur)  # Vérifie que le capteur est bien créé


    def test_set_vitesse_roues(self):
        """Vérifie la mise à jour des vitesses des roues."""
        self.robot.set_vitesse_roues(400 * (1/60), 350 * (1/60))
        self.assertEqual(self.robot.vitesse_roue_gauche, 400 * (1/60))
        self.assertEqual(self.robot.vitesse_roue_droite, 350 * (1/60))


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
        self.robot.aller_en_avant()

        #Le robot doit se déplacer de 5 cm (vitesse linéaire) dans la direction de son orientation
        self.assertTrue(isclose(self.robot.x, 55))
        self.assertEqual(self.robot.y, 50)
    
    def test_rotation(self):
        """Vérifie que le robot tourne correctement."""
        self.robot.set_vitesse_roues(300 * (1/60), -300 * (1/60))
        angle_avant = self.robot.orientation
        self.robot.aller_en_avant()
        self.assertNotEqual(self.robot.orientation, angle_avant)

    def test_capteur_distance(self):
        """Teste la détection d'obstacle par le capteur."""
        obstacle = Obstacle((60, 50), 5, 'C')
        self.environnement.liste_obs.append(obstacle)
        _, _, distance = self.robot.capteur.detecter_obstacle(self.environnement)
        self.assertLess(distance, 20)
    
    def test_mise_a_jour_distance(self):
        """Teste la mise à jour de la distance parcourue."""
        self.robot.mise_a_jour_distance(10)
        self.assertEqual(self.robot.distance_parcourue, 10)




    # A revoir

    # def test_aller_en_avant_hors_lim(self):
    #     """Test si le robot ne se déplace pas en dehors des limites"""
    #     initial_x, initial_y = self.robot.x, self.robot.y

    #     # Essayer de déplacer le robot hors des limites
    #     self.robot.x = 9  # Position proche du bord
    #     self.robot.y = 9  # Position proche du bord
    #     self.robot.set_vitesse_roues(10, 10)  # Vitesse assez rapide pour dépasser les limites

    #     self.robot.aller_en_avant()  # Essayer de se déplacer
    #     self.assertEqual(self.robot.x, initial_x)  # La position x ne devrait pas avoir changé
    #     self.assertEqual(self.robot.y, initial_y)  # La position y ne devrait pas avoir changé

    # def test_collision_obstacle(self):
    #     """Test si le robot détecte une collision avec un obstacle"""
    #     # Ajouter un obstacle dans l'environnement
    #     obstacle = {'categorie': 'C', 'centre': (52, 50), 'cote': 1}  # Exemple d'obstacle carré
    #     self.environnement.liste_obs.append(obstacle)

    #     initial_x, initial_y = self.robot.x, self.robot.y

    #     # Déplacer le robot vers l'obstacle
    #     self.robot.x = 55
    #     self.robot.y = 50
    #     self.robot.set_vitesse_roues(300 * (1/60), 300 * (1/60))

    #     self.robot.aller_en_avant()  # Tenter de se déplacer
    #     self.assertEqual(self.robot.x, initial_x)  # La position x ne devrait pas changer
    #     self.assertEqual(self.robot.y, initial_y)  # La position y ne devrait pas changer

    
    # def test_compteur_de_vitesse(self):
    #     """Teste la fonction compteur_de_vitesse"""
    #     ancienne_position = (self.robot.x, self.robot.y)
    #     ancien_temps = time.get_ticks() / 1000  # Temps en secondes
    #     time.delay(100)  # Attendre un peu pour simuler du mouvement
    #     vitesse = self.robot.compteur_de_vitesse(self.robot, ancienne_position, ancien_temps)
    #     self.assertGreater(vitesse, 0, "La vitesse devrait être positive")

if __name__ == '__main__':
    unittest.main()