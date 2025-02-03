import unittest 
from simulation import Robot,Environment,Obstacle

class TestRobot(unittest.TestCase):
    """"classe pour test pour la classe de robot"""
    def setUp(self):
        self.robot = Robot(400,400)
    
class TestEnvironment(unittest.TestCase):
    """classe  pour tester la classe environment"""
    def setUp(self):
        self.environnement = Environment(1000,1000)
        self.robot = Robot(300,450)    

    def test_hors_limite(self):
        self.assertFalse(self.robot.x < 0 or self.robot.x >= self.environnement.largeur or self.robot.y < 0 or self.robot.y >= self.environnement.longueur)
class TestObstacle(unittest.TestCase):
    """"""
    def setUp(self):
        self.obstacle = Obstacle(categorie='C', centre=(500, 500), cote=60)

if __name__ == '__main__' :
    unittest.main()