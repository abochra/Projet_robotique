from ..simulation import Robot, CapteurDistance

from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 

# Strategies pour le controller de gestion des taches + complexes 
class StrategieAvance():
    def __init__(self, distance, vitesse,robot,environnement):
        """Constructeur de la strategie pour avance
        Initialise la distance à parcourir, la vitesse des roues, et l'objet Robot 
        :distance: distance à parcourir
        :vitesse: des roues
        :robot: objet associé
        """
        self.actif = False
        self.distance = distance
        self.d_arret = 30
        self.vitesse = vitesse
        self.robot = robot
        self.environnement = environnement

    def mise_a_jour(self):
        """Met à jour la position du robot en avançant."""
        if self.actif:
            self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
            (vitesseLin,_) = self.robot.calculer_vitesse()
            self.robot.distance_parcourue += vitesseLin * 0.1
            print(f"distane {self.robot.distance_parcourue } seuil {self.distance}")
            self.robot.aller_en_avant()
            if self.robot.distance_parcourue >= self.distance or self.environnement.detecter_approche_obstacle(self.robot,self.d_arret) :
                self.arret()


    def arret(self):
        """Vérifie si la distance parcourue a atteint la distance cible et arrête le robot."""
        print(f"distane {self.robot.distance_parcourue } seuil {self.distance}")
        if self.robot.distance_parcourue >= self.distance or self.environnement.detecter_approche_obstacle(self.robot,self.d_arret):
            self.robot.set_vitesse_roues(0, 0)
            self.robot.distance_parcourue = 0
            self.actif = False
            return True
        return False
    
    def start(self):
        """Lance la stratégie."""
        self.robot.distance_parcourue = 0
        self.robot.angle_parcouru = 0
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
        self.actif = True
