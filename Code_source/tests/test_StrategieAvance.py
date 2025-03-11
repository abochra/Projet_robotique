from BSKRA.controller.StrategieAvance import StrategieAvance
from BSKRA.simulation.Robot_CapteurDistance import Robot
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment
import unittest
import time
import unittest
import random


class TestStrategieAvance(unittest.TestCase):

	def setUp(self):
		self.e = Environment(80, 80, 1)
		self.r = Robot(5, 6)
		self.random_vitesse = random.randint(50, 100)
		self.s = StrategieAvance(0, self.random_vitesse, self.r)
		
	# def test_stratavance(self):
	# 	self.assertIsInstance(self.s.robot, Robot)
	# 	self.assertEqual(self.s.distance, 0)
	# 	self.assertEqual(self.s.vitesse, self.random_vitesse)


if __name__ == '__main__':
	unittest.main()
    