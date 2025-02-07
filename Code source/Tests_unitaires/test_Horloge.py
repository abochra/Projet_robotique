import unittest
import math
from time import sleep
import pygame
from ..simulation import Robot,Environment,Obstacle,Horloge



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
