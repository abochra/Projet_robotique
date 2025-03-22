import unittest
from unittest.mock import MagicMock
from BSKRA import StrategieSeq

class TestStrategieSeq(unittest.TestCase):
    def setUp(self):
        self.mock_robot = MagicMock()
        self.mock_strat1 = MagicMock()
        self.mock_strat2 = MagicMock()
        self.mock_strat3 = MagicMock()
        
        self.strategies = [self.mock_strat1, self.mock_strat2, self.mock_strat3]
        self.strategie_seq = StrategieSeq(self.strategies, self.mock_robot)