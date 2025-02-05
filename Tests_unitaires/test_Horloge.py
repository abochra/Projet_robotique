import unittest
import time

from simulation import Horloge   # type: ignore

# Constantes pour les unités de temps
MILLISECONDE = 1e-3  # 1 ms = 0.001 s
SECONDE = 1  # 1 s

class TestHorloge(unittest.TestCase):
    def setUp(self):
        """Création d'une nouvelle instance d'Horloge avant chaque test."""
        self.horloge = Horloge() 

    def test_get_temps_ecoule(self):
        """Vérifie que le temps écoulé est correct après une courte attente."""
        time.sleep(0.1)  # Attendre 100 millisecondes
        secondes, millisecondes = self.horloge.get_temps_ecoule()  
        # Vérif
        self.assertGreaterEqual(secondes, 0, "Les secondes ne doivent pas être négatives")
        self.assertTrue(0 <= millisecondes < 1000, "Les millisecondes doivent être entre 0 et 999")
        self.assertAlmostEqual(secondes + millisecondes * MILLISECONDE, 0.1, delta=0.02, msg="Le temps écoulé doit être environ 0.1s")

    def test_actualiser_affichage(self):
        """Vérifie que l'attente pour un certain FPS est correcte."""
        debut = time.time()
        self.horloge.actualiser_affichage(2)  
        fin = time.time()
        temps_ecoule = fin - debut
        self.assertAlmostEqual(temps_ecoule, 0.5, delta=0.05, msg="Le délai d'attente doit être d'environ 0.5s")

if __name__ == "__main__":
    unittest.main()

# python -m unittest tests.test_Horloge
