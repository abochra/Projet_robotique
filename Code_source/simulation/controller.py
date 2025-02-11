from time import sleep
from math import *
from simulation import *
from threading import Thread //gere les actions du robot de maniere concurrente

class StratAvance(): 
    def __init__(self, distance, vitesse): 
        """constructeur de la strategie pour avancer
        :distance: en float la distance
        :vistesse: en float la vitesse des roues 
        """
        self.distance = distance
		self.vitesse = vitesse
    
    def maj(self): 
        """mise a jour de la strategie
        """
        