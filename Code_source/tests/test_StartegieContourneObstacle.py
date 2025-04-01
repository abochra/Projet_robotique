import unittest
from unittest.mock import MagicMock
from BSKRA import StrategieContourneObstacle

class TestStrategieContourneObstacle(unittest.TestCase):
    def setUp(self):
        self.mock_adapter = MagicMock()
        self.mock_adapter.robot = MagicMock()
        self.mock_adapter.get_dist_obstacle.return_value = 100
        self.mock_adapter.get_distance_parcourue.return_value = 0
        self.strategie_contourne = StrategieContourneObstacle(self.mock_adapter, 100, 10)