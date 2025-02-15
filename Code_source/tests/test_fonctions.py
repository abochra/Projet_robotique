import unittest
import pygame
from ..simulation import Robot, Environment, Obstacle
from ..interface import affichage_obstacle_sur_interface, tracer_carre_sur_interface
class TestFonctions(unittest.TestCase):
    def setUp(self):
        """Méthode exécutée avant chaque test pour initialiser les objets"""
        pygame.init()
        # Initialiser un écran
        self.screen = pygame.display.set_mode((800, 600))
        # Créer un robot
        self.robot = Robot(x=100, y=100, orientation=0)
        # Créer un environnement sans obstacles
        self.env = Environment(1000, 1000)
        # Créer une liste d'obstacles
        self.obstacles = [
            Obstacle(categorie='C', centre=(200, 200), cote=50),
            Obstacle(categorie='O', centre=(400, 400), cote=25),
            Obstacle(categorie='R', centre=(600, 300), cote=100, cote_r=50)
        ]
        
    def test_afficher_obstacle(self):
        """Teste la fonction afficher_obstacle"""
        try:
            affichage_obstacle_sur_interface(self.screen, self.obstacles)
        except Exception as e:
            self.fail(f"La fonction afficher_obstacle a levé une exception : {e}")
    
    def test_tracer_carre(self):
        """Teste la fonction tracer_carre"""
        initial_x, initial_y = self.robot.x, self.robot.y  # La position initiale du robot
        tracer_carre_sur_interface(self.screen, self.robot, 100, self.env, self.obstacles)
        # Vérifier que le robot revient à sa position initiale
        self.assertEqual(self.robot.x, initial_x, "Le robot ne revient pas à sa position initiale en X")
        self.assertEqual(self.robot.y, initial_y, "Le robot ne revient pas à sa position initiale en Y")

    
        
    def tearDown(self):
        """Méthode exécutée après chaque test pour nettoyer l'environnement"""
        pygame.quit()

if __name__ == '__main__':
    unittest.main()
