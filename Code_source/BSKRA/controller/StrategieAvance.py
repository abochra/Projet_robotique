import time
import math

from ..simulation import Environment, Obstacle, Horloge
from ..simulation import Robot, CapteurDistance

from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 

# Strategies pour le controller de gestion des taches + complexes 
class StrategieAvance():
    def __init__(self, distance, vitesse,robot):
        """Constructeur de la strategie pour avance
        Initialise la distance à parcourir, la vitesse des roues, et l'objet Robot 
        :distance: distance à parcourir
        :vitesse: des roues
        :robot: objet associé
        """
        self.distance = distance
        self.vitesse = vitesse
        self.robot = robot
        self.robot.distance_parcourue = 0  # initialise la distance parcourue 

    def mise_a_jour(self):
        """ Mise a jour de la strategie
        Met à jour la vitesse du robot pour qu'il avance
        Ajoute également la distance parcourue à chaque itération 
        (on suppose une durée de 0,1 seconde a chq maj ok?).
        """
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
        self.robot.distance_parcourue += self.vitesse * 0.1

    def arret(self):
        """Vérifie si la distance parcourue par le robot a atteint ou dépassé la distance
        a parcourir spécifiée dans l'initialisation 
        Si c'est le cas, arrête le robot et retourne True
        """
        if self.robot.distance_parcourue >= self.distance:
            self.robot.set_vitesse_roues(0, 0)  # Stop
            self.robot.distance_parcourue = 0  # Reset for next operation
            return True
        if self.robot.distance_parcourue < 0:
            print("Erreur: La distance parcourue ne peut pas être négative.")
            return True
        return False
