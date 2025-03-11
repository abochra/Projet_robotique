from ..simulation import Robot, CapteurDistance

from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 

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
        self.actif = False  # Ajout d'un indicateur d'activite


    def mise_a_jour(self):
        """Met à jour la vitesse des roues du robot pour qu'il tourne sur place
        et ajoute l'angle parcouru à chaque itération."""
        if self.actif:
            self.robot.set_vitesse_roues(self.dps, -self.dps)
            (_,vitesseAng) = self.robot.calculer_vitesse()
            self.robot.angle_parcouru += vitesseAng * 0.1
            self.robot.aller_en_avant() #sans cette instruction le robot ne tourne pzs en simulation!!
            if abs(self.robot.angle_parcouru) >= abs(self.angle):
                self.arret()

    def arret(self):
        """Vérifie si l'angle parcouru par le robot a atteint ou dépassé l'angle voulu.
        Si c'est le cas, arrête le robot et retourne True."""
        if abs(self.robot.angle_parcouru) >= abs(self.angle):
            self.robot.set_vitesse_roues(0, 0)
            self.robot.angle_parcouru = 0
            self.actif = False
            return True
        return False
    
    def start(self):
        """Démarre la stratégie."""
        print(f"Démarrage de la stratégie de rotation de {self.angle}.")
        self.robot.angle_parcouru = 0
        self.actif = True
