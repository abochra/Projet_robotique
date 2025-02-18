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
        self.strategie = None

        # methodes actions de base
    def avancer(self, vitesse_gauche, vitesse_droite, duree):
        """  Deplace le robot en avant pendant une durée spécifique
        :vitesse_gauche: vitesse de la roue gauche 
        :vitesse_droite: vitesse de la roue droite
        :duree: durée pendant lql le robot se deplace 
        """
        if not self.environnement.hors_limite(self.robot.x, self.robot.y):
            self.robot.set_vitesse_roues(vitesse_gauche, vitesse_droite)
            start_time = time.time()
            while time.time() - start_time < duree:
                self.robot.mise_a_jour_position(self.environnement)
                time.sleep(0.1)
        else:
            print("Le robot ne peut pas avancer hors des limites de l'environnement.")
    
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
    
    def step(self):
        """
        Met a jour la strategie en cours du robot et gere les actions
    """
        if self.strategie:
            # Mise a jour de la strategie en cours
            self.strategie.mise_a_jour()

            # Verification si la strategie doit s'arreter
            if self.strategie.arret():
                self.strategie = None

        # Nouvelle logique pour des actions basees sur la detection d'obstacles ou un suivi de parcours
        if self.verifier_proximite_obstacle():
            # Si un obstacle est detecte, on definit la strategie pour l eviter
            self.strategie = Controller.StrategieEviteObstacle(self.robot)
        elif self.robot.distance_parcourue == 0:
            # Si le robot n a pas encore parcouru de distance, on initialise un parcours
            self.strategie = Controller.StrategieSuiviParcours([100, 200, 150], self.robot)
        else:
            # Si aucune autre strategie n'est definie, on fait avancer le robot
            self.strategie = Controller.StrategieAvance(self.robot)

    def tracer_carre(self, distance):
        """Utilise la strategie TracerCarre pour faire avancer le robot en forme de carré.
        :distance: distance à parcourir pour chaque côté du carré
        """
        from .StrategieTracerCarre import TracerCarre
        self.strategie = TracerCarre(self.robot, distance)
