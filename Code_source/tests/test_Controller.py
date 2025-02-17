from ..simulation import StratAvance
import unittest

class TestStratAvance(unittest.TestCase):
    def setUp(self):
        """Initialisation de la stratégie d'avancer
        """
        self.distance = 10.3
        self.vitesse = 0.0