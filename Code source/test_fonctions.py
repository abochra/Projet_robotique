import unittest
import pygame

from fonctions import afficher_obstacle, tracer_carre, est_dans_objet, compteur_de_vitesse

from simulation import Robot, Environment, Obstacle

class TestFonctions(unittest.TestCase): #TestCase : classe de unittest qui permet de structurer, d'exécuter et de vérifier des tests unitaires
    def setUp(self):
        """Méthode exécutée avant chaque test pour initialiser les objets"""
        pygame.init()
        # Initialiser un écran-> teste l'affichage des obstacles et du robot
        self.screen = pygame.display.set_mode((800, 600))
        # Créer un robot 
        self.robot = Robot(x=100, y=100, orientation=0, vitesse_roue_gauche=1)
        # Créer un environnement sans obstacles
        self.env = Environment()
        # Créer une liste d'obstacles 
        self.obstacles = [  Obstacle(categorie='C', centre=(200, 200), cote=50),
                            Obstacle(categorie='O', centre=(400, 400), cote=25),
                            Obstacle(categorie='R', centre=(600, 300), cote=100, cote_r=50) ]
        
    def  test_afficher_obstacle(self):
        """Teste la fonction afficher_obstacle"""
        # On affiche les obstacles + on vérifie que le dessin ne donne pas d'erreurs on capture l'erreur si on a une exception
        try:
            afficher_obstacle(self.screen, self.obstacles)
        except Exception as e:
            self.fail(f"La fonction afficher_obstacle a levé une exception : {e}")
    