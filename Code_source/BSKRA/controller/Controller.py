import time
import math

from ..simulation import Environment, Obstacle, Horloge
from ..simulation import Robot, CapteurDistance

from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 

class Controller:
        # constructeur du controller
    def __init__(self, x, y, vitesse_gauche, vitesse_droite, largeur, longueur, obstacles = []):
        """ Initialise le controller en initialisant le robot l'environment et l'horloge
        :x: position x
        :y: position y
        :orientation: angle en degrés
        :vitesse_droite: vitesse de déplacement de la roue droite 
        :vitesse_gauche: vitesse de déplacement de la roue gauche
        :largeur: largeur de l'environnement
        :longueur: longueur de l'environnement
        :obstacles: liste des obstacles dans l'environnement
        """
        self.robot = Robot(x, y)
        self.robot.set_vitesse_roues(vitesse_gauche, vitesse_droite)
        self.environnement = Environment(largeur, longueur, obstacles)
        self.horloge = Horloge()

        # methodes actions de base
    def avancer(self, vitesse_gauche, vitesse_droite, duree):
        """  Deplace le robot en avant pendant une durée spécifique
        :vitesse_gauche: vitesse de la roue gauche 
        :vitesse_droite: vitesse de la roue droite
        :duree: durée pendant lql le robot se deplace 
        """
        self.robot.set_vitesse_roues(vitesse_gauche, vitesse_droite)
        start_time = time.time()
        while time.time() - start_time < duree:
            self.robot.mise_a_jour_position(self.environnement)
            time.sleep(0.1)
    
    def tourner_droite(self, vitesse, duree):
        """ fait tourner le robot à droite en mettant la roue gauche
        à une vitesse positive et la roue droite à une vitesse négative
        pour une durée spécifiée
        :vitesse: vitesse du robot 
        :duree: durée pendant lql le robot se deplace
        """
        self.avancer(vitesse, -vitesse, duree)

    def tourner_gauche(self, vitesse, duree):
        """ fait tourner le robot à gauche en mettant la roue gauche à 
        une vitesse négative et la roue droite à une vitesse positive pour 
        une durée spécifiée
        :vitesse: vitesse du robot 
        :duree: durée pendant lql le robot se deplace
        """
        self.avancer(-vitesse, vitesse, duree)

        # methodes de detection / surveillance
    def detecter_obstacle(self):
        """utilise le capteur du robot pour détecter des obstacles dans 
        l'environnement et retourne les coordonnées de l'obstacle détecté
        """
        return self.robot.capteur.detecter_obstacle(self.environnement)

    def verifier_proximite_obstacle(self, distance_seuil = 60):
        """vérifie si le robot est proche d'un obstacle. 
        Utilise une méthode de l'environnement pour détecter la proximité des obstacles 
        et retourne True si un obstacle est détecté à une distance inférieure 
        au seuil spécifié
        """
        return self.environnement.detecter_approche_obstacle(self.robot, distance_seuil)


