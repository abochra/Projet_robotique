import unittest
from BSKRA import MockupRobot

class TestMockupRobot(unittest.TestCase):

    def setUp(self):
        """Initialisation d'un MockupRobot avant chaque test."""
        self.robot = MockupRobot()