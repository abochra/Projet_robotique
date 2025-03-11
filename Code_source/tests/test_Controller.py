from BSKRA import Controller, Robot, Environment, Horloge, StrategieAvance
import unittest
import time

class TestController(unittest.TestCase):
    """Classe de test unitaire pour la classe Controller"""

    def setUp(self):
        """Initialisation du contrôleur, robot et environnement"""
        self.robot = Robot(300, 450)  
        self.environnement = Environment(1000, 1000)
        self.horloge= Horloge() 
        self.controller = Controller([])  

    def test_ajout_commandes(self):
        """Teste l'ajout de commandes dans le contrôleur"""
        strategie = StrategieAvance(50, 300 * (1/60), self.robot,self.environnement)
        self.controller.ajout_commandes(strategie)
        self.assertEqual(len(self.controller.strategie), 1)
        self.assertIsInstance(self.controller.strategie[0], StrategieAvance)

    # def test_execution_strategie_avance(self):
    #     """Teste si le contrôleur exécute bien une stratégie d'avancement"""
    #     strategie = StrategieAvance(50, 300 * (1/60), self.robot)
    #     self.controller.ajout_commandes(strategie)
    #     self.controller.start()
    #     time.sleep(0.2)
    #     self.assertGreater(self.robot.distance_parcourue, 0)
    # def test_avancer(self):
    #     """Teste la méthode avancer pour déplacer le robot pendant une durée spécifique"""
    #     initial_x = self.controller.robot.x
    #     initial_y = self.controller.robot.y
    #     self.controller.avancer(1, 1, 2) 
    #     self.assertGreater(self.controller.robot.x, initial_x)
    #     self.assertGreater(self.controller.robot.y, initial_y)

    # def test_tourner_droite(self):
    #     """Teste la méthode tourner_droite pour faire tourner le robot à droite"""
    #     initial_x = self.controller.robot.x
    #     initial_y = self.controller.robot.y
    #     self.controller.tourner_droite(1, 1)  
    #     self.assertNotEqual(self.controller.robot.x, initial_x)  
    #     self.assertNotEqual(self.controller.robot.y, initial_y)  

    # def test_tourner_gauche(self):
    #     """Teste la méthode tourner_gauche pour faire tourner le robot à gauche"""
    #     initial_x = self.controller.robot.x
    #     initial_y = self.controller.robot.y
    #     self.controller.tourner_gauche(1, 1) 
    #     self.assertNotEqual(self.controller.robot.x, initial_x)  
    #     self.assertNotEqual(self.controller.robot.y, initial_y)  

    # def test_detecter_obstacle(self):
    #     obstacles = self.controller.detecter_obstacle()  
    #     self.assertEqual(obstacles, [])  

    # def test_verifier_proximite_obstacle(self):
    #     """Teste la méthode verifier_proximite_obstacle du controller"""
    #     result = self.controller.verifier_proximite_obstacle(60)  
    #     self.assertFalse(result)  

if __name__ == '__main__':
    unittest.main()
