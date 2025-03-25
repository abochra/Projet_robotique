import unittest
import time

from BSKRA import Horloge   # type: ignore



class TestHorloge(unittest.TestCase):
    def setUp(self):
        self.clock = Horloge()

    def test_initial_time(self):
        self.assertEqual(self.clock.time, 0)

    def test_tick(self):
        self.clock.tick()
        self.assertEqual(self.clock.time, 1)

if __name__ == '__main__':
    unittest.main()

