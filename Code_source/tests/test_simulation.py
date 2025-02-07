import unittest 
import math
from time import sleep
import pygame
from ..simulation import Robot,Environment,Obstacle,Horloge

class TestRobot(unittest.TestCase):
    """"Classe de test unitaire pour la classe Robot"""
    def setUp(self):
        """Initialisation de l'environnement et du robot"""
        self.robot = Robot(400,400) # Position initiale du robot
        self.environnement = Environment(1000,1000) # Environnement de 1000x1000
    
    def test_aller_en_avant(self):
        """Test du deplacement du robot en avant dans la direction actuelle
        -Verifie si les nouvelles coordonnees du robot sont correctes apres un deplacement
        -Verifie egalement si le robot ne se deplace pas lorsqu'il est hors des limites
        """
        self.robot.aller_en_avant(self.environnement)
        test_x = 400 + self.robot.vitesse_roue_gauche * math.cos(math.radians(0)) #nouvelle coordonnee de x apres deplacement
        test_y = 400 - self.robot.vitesse_roue_gauche  * math.sin(math.radians(0)) #nouvelle coordonnee de y apres deplacement

        self.assertEqual(self.robot.x, test_x)
        self.assertEqual(self.robot.y, test_y)

        #Verifie si le robot ne bouge pas quand il est hors limite
        self.robot.x = 1000 #intialisation de x
        self.robot.y = 1000 #intialisation de y
        self.robot.aller_en_avant(self.environnement)

        self.assertEqual(self.robot.x, 1000) 
        self.assertEqual(self.robot.y, 1000)
    
    def test_aller_en_arriere(self):
        """Test du deplacement du robot en arriere dans la direction actuelle.
        -Verifie si les nouvelles coordonneees du robot sont correctes apres un deplacement en arriere
        -Verifie egalement si le robot ne se deplace pas lorsqu'il est hors des limites
        """
        self.robot.aller_en_arriere(self.environnement)
        test_x = 400 - self.robot.vitesse_roue_gauche  * math.cos(math.radians(0)) #nouvelle coordonnee de x apres deplacement
        test_y = 400 + self.robot.vitesse_roue_gauche  * math.sin(math.radians(0)) #nouvelle coordonnee de y apres deplacement

        self.assertEqual(self.robot.x, test_x)
        self.assertEqual(self.robot.y, test_y)

        #Verifie si le robot ne bouge pas quand il est hors limite
        self.robot.x = 1000 #intialisation de x
        self.robot.y = 1000 #intialisation de y
        self.robot.aller_en_arriere(self.environnement)

        self.assertEqual(self.robot.x, 1000) 
        self.assertEqual(self.robot.y, 1000)

    def test_tourne_a_gauche(self):
        """Verifie si le robot tourne de l'angle correct vers la gauche"""
        self.robot.orientation = 0
        self.robot.tourne_a_gauche(90)

        self.assertEqual(90,self.robot.orientation)

    def test_tourne_a_droite(self):
        """Verifie si le robot tourne de l'angle correct vers la droite"""
        self.robot.orientation = 90
        self.robot.tourne_a_droite(90)

        self.assertEqual(0,self.robot.orientation)


class TestEnvironment(unittest.TestCase):
    """Classe de test unitaire pour la classe Environment"""
    def setUp(self):
        """Initialisation de l'environnement et du robot"""
        self.environnement = Environment(1000,1000)
        self.robot = Robot(300,450)    

    def test_hors_limite(self):
        """verifie si le robot depasse les limites de l'environnement"""
        self.assertFalse(self.robot.x < 0 or self.robot.x >= self.environnement.largeur or self.robot.y < 0 or self.robot.y >= self.environnement.longueur)

class TestObstacle(unittest.TestCase):
    """Classe de test unitaire pour la classe Obstacle"""
    def setUp(self):
        """Initialisation d'un obstacle"""
        self.obstacle = Obstacle(categorie='C', centre=(500, 500), cote=60)

class TestHorloge(unittest.TestCase):
    """Classe de test unitaire pour la classe Horloge"""
    def setUp(self):
        """Initialisation de l'horloge"""
        pygame.init()  #initialiser pygame
        self.horloge = Horloge()  #creer une instance de la classe Horloge
    
    def test_temps_passé(self):
        """verifie le temps ecoule"""
        sleep(1)  #attendre 1 seconde pour simuler le passage du temps
        secondes, millisecondes = self.horloge.temps_passé()
        
        self.assertEqual(secondes, 1)  #verifie que 1 seconde est ecoule
        self.assertEqual(millisecondes, 0)  #verifie qu'il n'y a pas de millisecondes restantes

    def test_tick(self):
        """Test de la methode tick"""
        fps = 60
        debut_ticks = pygame.time.get_ticks()
        
        self.horloge.tick(fps)
        
        #verifie si le temps a bien ete retarde
        elapsed_time = pygame.time.get_ticks() - debut_ticks
        temps_attendu = 1000 / fps  #temps attendu entre les frames
        
        self.assertAlmostEqual(elapsed_time, temps_attendu, delta=10)  #verifie que le delai est respecte avec une marge de delta=10
    
    pygame.quit()  

if __name__ == '__main__' :
    unittest.main()
        