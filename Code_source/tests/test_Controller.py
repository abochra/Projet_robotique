from BSKRA import Controller, Robot, Environment, Horloge, StrategieAvance
import unittest
import time

class TestController(unittest.TestCase):
    def setUp(self):
        self.mock_strat = MockStrategy()
        self.controller = Controller([self.mock_strat])
    
    def test_init(self):
        self.assertTrue(self.controller.actif)
        self.assertEqual(self.controller.comd_cour, 0)
        self.assertEqual(len(self.controller.strategie), 1)
    
    def test_arret(self):
        self.assertFalse(self.controller.arret())
        self.controller.comd_cour = 1
        self.assertTrue(self.controller.arret())
        
    def test_ajout_commandes(self):
        new_strat = MockStrategy()
        self.controller.ajout_commandes(new_strat)
        self.assertEqual(len(self.controller.strategie), 2)

#versions simplifiee imitant le comportement des vraie classe strategy et adapter 
class MockStrategy:
    def __init__(self):
        self.adapter = MockAdapter()
        
    def arret(self):
        return False
        
    def mise_a_jour(self):
        pass

class MockAdapter:
    def set_vitesse(self, v1, v2):
        self.actif = False
        pass

if __name__ == '__main__':
    unittest.main()
