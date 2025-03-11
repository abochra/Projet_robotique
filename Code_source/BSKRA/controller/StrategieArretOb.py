from ..simulation import Environment, Obstacle
from ..simulation import Robot, CapteurDistance

from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 


class StrategieArretOb():
    def __init__(self, dist, vitesse, robot,environnement):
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
        self.environnement = environnement
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
        self.d_arret = 30  # distance du robot a l'obstacle a lql  le robot doit s'arrêter
           
    def mise_a_jour(self):
        """Mise a jour de la strategie pour que le robot avance 
        """
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
        (vitesseLin,_) = self.robot.calculer_vitesse()
        self.robot.distance_parcourue += vitesseLin * 0.1
        print(f"distane {self.robot.distance_parcourue } seuil {self.dist}")
        self.robot.aller_en_avant()
        if self.environnement.detecter_approche_obstacle(self.robot,self.d_arret):
            self.arret()

    def arret(self):
        """Vérifie si la distance parcourue par le robot a atteint ou dépassé la distance 
        voulue ou bien
        si le capteur de distance du robot a détecté un obstacle à une distance inférieure à 3
        fois le rayon de la roue. 
        Si l'une de ces conditions : arrête le robot et retourne True
        """
        if self.environnement.detecter_approche_obstacle(self.robot,self.d_arret):
            self.robot.distance_parcourue = 0
            self.robot.angle_parcouru = 0
            self.robot.set_vitesse_roues(0, 0)
            self.actif = False
            return True
        return False


    def start(self): 
        """Démarre la stratégie en réinitialisant le robot et en activant la stratégie."""
        self.robot.distance_parcourue = 0
        self.robot.angle_parcouru = 0
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)  # Redémarrer le robot avec la vitesse donnée
        self.actif = True  # La stratégie est maintenant active