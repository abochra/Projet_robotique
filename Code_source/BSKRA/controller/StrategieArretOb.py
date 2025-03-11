from ..simulation import Environment, Obstacle
from ..simulation import Robot, CapteurDistance

from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 


class StrategieArretOb():
    def __init__(self, dist, vitesse, robot):
        """Constructeur de la strategie pour s'arreter a un obstacle/mur
        Initialise la distance, la vitesse et le robot
        :dist: distance a parcourir au max
        :vitesse: vitesse des roues 
        :robot: objet associe
        """
        self.actif = False ##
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
            self.actif = False
            return True
        return False

    def start(self) : 
        """ Lance la commande """
        self.robot.distance_parcourue = 0
        self.actif = True