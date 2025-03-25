import unittest
import time
from BSKRA.simulation.Environment_Obstacle_Horloge import Horloge

class TestHorloge(unittest.TestCase):
    def setUp(self):
        self.clock = Horloge()

    def test_get_temps_ecoule(self):
        time.sleep(0.1)  # Attendre 100 ms
        secondes, millisecondes = self.clock.get_temps_ecoule()
        self.assertTrue(secondes >= 0)
        self.assertTrue(0 <= millisecondes < 1000)

    def test_actualiser_affichage(self):
        start_time = time.time()
        self.clock.actualiser_affichage(fps=30)
        elapsed_time = time.time() - start_time
        self.assertAlmostEqual(elapsed_time, 1/30, delta=0.01)

if __name__ == '__main__':
    unittest.main()