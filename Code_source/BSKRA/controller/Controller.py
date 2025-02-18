from time import sleep
from math import *

from simulation.Environment_Obstacle_Horloge import *
from simulation.Robot_CapteurDistance import *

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
            self.robot.set_vitesse_roues(0, 0) # arret 
            self.robot.distance_parcourue = 0 # pret pour la prochaine operation
            return True
        return False

class StrategieTourne():
    def __init__(self, angle, dps, robot):
        """Constructeur de la strategie pour tourner
        Initialise l'angle pr tourner, la vitesse angulaire,et l'objet Robot associé.
        :angle: angle en degre souhaite
        :dps: vitesse angulaire en degre par seconde (dps)
        :robot: objet associe
        """
        self.angle = angle
        self.dps = dps
        self.robot = robot
        self.robot.angle_parcouru = 0 

    def mise_a_jour(self):
        """Mise a jour de la strat
        Met à jour la vitesse des roues du robot pour qu'il tourne sur place
        Ajoute l'angle parcouru chq ite
        """
        self.robot.set_vitesse_roues(self.dps, -self.dps)
        self.robot.angle_parcouru += self.dps * 0.1

    def arret(self):
        """Vérifie si l'angle parcouru par le robot a atteint ou dépassé l'angle voulu 
        Si c'est le cas, arrête le robot et retourne True
        """
        if abs(self.robot.angle_parcouru) >= abs(self.angle): # abs : valeur absolue on arrondit
            self.robot.set_vitesse_roues(0, 0)
            self.robot.angle_parcouru = 0
            return True
        return False

class StrategieArretOb():
    def __init__(self, dist, vitesse, robot):
        """Constructeur de la strategie pour s'arreter a un obstacle/mur
        Initialise la distance, la vitesse et le robot
        :dist: distance a parcourir au max
        :vitesse: vitesse des roues 
        :robot: objet associe
        """
        self.dist = dist
        self.vitesse = vitesse
        self.robot = robot
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
        self.d_arret = 3 * self.robot.rayon_roue  # distance du robot a l'obstacle a lql  le robot doit s'arrêter
            # on met une distance de securite de 3 (+ou-?) fois le rayon de la roue

    def mise_a_jour(self):
        """Mise a jour de la strategie pour que le robot avance 
        """
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)

    def arret(self):
        """Vérifie si la distance parcourue par le robot a atteint ou dépassé la distance 
        voulue ou bien
        si le capteur de distance du robot a détecté un obstacle à une distance inférieure à 3
        fois le rayon de la roue. 
        Si l'une de ces conditions : arrête le robot et retourne True
        """
        distance_a_ob = self.robot.capteur.detecter_obstacle(self.robot.environnement)
        if (self.robot.distance_parcourue >= self.dist) or (distance_a_ob < 3 * self.robot.rayon_roue):
            self.robot.distance_parcourue = 0
            self.robot.angle_parcouru = 0
            self.robot.set_vitesse_roues(0, 0)
            return True
        return False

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
