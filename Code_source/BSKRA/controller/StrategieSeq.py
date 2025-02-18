import time
import math

from ..simulation import Environment, Obstacle, Horloge
from ..simulation import Robot, CapteurDistance

from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 

# Strategies pour le controller de sequences de commandes 

class StrategieSeq():
    def __init__(self, liste, robot):
        """Constructeur de la strategie séquentielles des actions
        :liste: liste des strats a execute sequentiellement
        :robot: obj associe
        """
        self.liste = liste
        self.ind = 0 # indice courant de la liste des seq
        self.robot = robot

    def mise_a_jour(self):
        """Met à jour la stratégie actuelle dans la liste
        Si la stratégie actuelle est terminée, passe à la suivante
        """
        self.liste[self.ind].mise_a_jour()
        if self.liste[self.ind].arret(): # si fini
            self.ind += 1 # passe a la suivante

    def arret(self):
        """Vérifie si toutes les stratégies de la liste ont été exécutées
        Si c'est le cas : retourne True
        """
        return self.ind >= len(self.liste)
