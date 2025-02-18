from time import sleep
from math import *
from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 

class Controller:
    def __init__(self, robot, environnement):
        self.robot = robot
        self.environnement = environnement
        self.horloge = Horloge()
    


