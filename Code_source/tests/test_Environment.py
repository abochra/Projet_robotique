import unittest
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle

class TestEnvironment(unittest.TestCase):
    def setUp(self):
        self.env = Environment(largeur=1000, longueur=1000)

    def test_hors_limite(self):
        self.assertFalse(self.env.hors_limite(500, 500))  # Dans les limites
        self.assertTrue(self.env.hors_limite(1001, 500))  # Hors des limites (x)
        self.assertTrue(self.env.hors_limite(500, 1001))  # Hors des limites (y)

    def test_obstacle_trouve(self):
        obstacle = Obstacle(centre=(500, 500), cote=10, categorie='C')
        self.env.liste_obs.append(obstacle)
        self.assertTrue(self.env.obstacle_trouve(500, 500))  # Dans l'obstacle
        self.assertFalse(self.env.obstacle_trouve(0, 0))  # En dehors de l'obstacle

if __name__ == '__main__':
    unittest.main()