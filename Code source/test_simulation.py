import unittest 
import math
from simulation import Robot,Environment,Obstacle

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
        self.robot.aller_en_avant(self.environnement, 20)
        test_x = 400 + 20 * math.cos(math.radians(0)) #nouvelle coordonnee de x apres deplacement
        test_y = 400 - 20 * math.sin(math.radians(0)) #nouvelle coordonnee de y apres deplacement

        self.assertEqual(self.robot.x, test_x)
        self.assertEqual(self.robot.y, test_y)

        #Verifie si le robot ne bouge pas quand il est hors limite
        self.robot.x = 999 #intialisation de x
        self.robot.y = 999 #intialisation de y
        self.robot.aller_en_avant(self.environnement, 20)

        self.assertEqual(self.robot.x, 999) 
        self.assertEqual(self.robot.y, 999)
    
    def test_aller_en_arriere(self):
        """Test du deplacement du robot en arriere dans la direction actuelle.
        -Verifie si les nouvelles coordonneees du robot sont correctes apres un deplacement en arriere
        -Verifie egalement si le robot ne se deplace pas lorsqu'il est hors des limites
        """
        self.robot.aller_en_arriere(self.environnement)
        test_x = 400 - self.robot.vitesse * math.cos(math.radians(0)) #nouvelle coordonnee de x apres deplacement
        test_y = 400 + self.robot.vitesse * math.sin(math.radians(0)) #nouvelle coordonnee de y apres deplacement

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

    def test_tracer_carre(self):
        """-Verifie si le robot peut tracer un carre sans depasser les limites de l'environnement
        -Le robot doit commencer et finir e la meme position apres avoir tracer le carre
        """
        initial_x = self.robot.x
        initial_y = self.robot.y

        self.robot.tracer_carre(50, self.environnement, 20)

        #verifie que le point de debut et celle meme a la fin de tracer de carre
        self.assertEqual(self.robot.x, initial_x) 
        self.assertEqual(self.robot.y, initial_y)

        #verification de deplacement hors la limite lors de tracer un carre
        self.robot.x = 999 #intialisation de x
        self.robot.y = 999 #intialisation de y

        self.robot.tracer_carre(50, self.environnement, 20)
        self.assertTrue(self.robot.x <= self.environnement.largeur)
        self.assertTrue(self.robot.y <= self.environnement.longueur)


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

if __name__ == '__main__' :
    unittest.main()
        