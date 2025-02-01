import unittest
import pygame

from fonctions import afficher_obstacle, tracer_carre, est_dans_objet, compteur_de_vitesse

from simulation import Robot, Environment, Obstacle

class TestFonctions(unittest.TestCase):
    