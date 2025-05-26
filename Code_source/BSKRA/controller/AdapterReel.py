#from robot2I013 import Robot2I013 as Robot2I013
#from . import MockupRobot as Robot2I013 #vrai nom du package
import math
class AdapterReel:
    """
    Classe AdapterReel pour interfacer le mockup du vrai robot physique.

    Constructeur du robot réel 
        :robot: objet Robot
        
    """

    def __init__(self, MockupRobot):
        print("Initialisation du mockup du robot physique.")
        self.robot = MockupRobot
        self.distance_parcourue = 0
        self.angle_parcouru = 0
        self.encoder1 = 0
        self.encoder2 = 0

    # Fonctions de test du mockup qui utilisent les fonctions du robot réel

    def set_vitesse(self, dps1, dps2):
        """ fait avancer le robot proxy à la vitesse donnée
        :dpsG: degré par seconde souhaité
        :dpsD: 
        """
        self.robot.set_motor_dps(1, dps1)
        self.robot.set_motor_dps(2, dps2)
        print(f"Mockup: Avancer à la vitesse gauche {dps1} dps et droite {dps2} dps.")
        
    def tourner(self,dps):
        """ Fait tourner le robot à une vitesse angulaire donnée au proxy
        """
        if self.angle_parcouru >= 0:
            self.set_vitesse(dps, -dps)
        else:
            self.set_vitesse(-dps, dps) 

        
        print("Mockup: Le robot tourne.")

    def get_dist_obstacle(self):
        """ Renvoie la distance à l'obstacle le plus proche détecté par le capteur
        """
        return self.robot.get_distance()
    
    def get_distance_parcourue(self):
        """ mise à jour de la distance parcourue par le robot (adapter)
        """
        ang_g, ang_d = self.robot.get_motor_position()
        new_g = ang_g - self.encoder1
        new_d = ang_d - self.encoder2
        dist_g = (new_g/360) * self.robot.WHEEL_CIRCUMFERENCE
        dist_d = (new_d/360) * self.robot.WHEEL_CIRCUMFERENCE
        self.encoder1 = ang_g
        self.encoder2 = ang_d
        #self.reset()
        #print(f"Mockup: Mise à jour de la distance parcourue: {self.distance_parcourue} unités.")
        return (dist_g + dist_d)/2
    
    def reset(self):
        self.robot.offset_motor_encoder(1, self.robot.read_encoders()[0])
        self.robot.offset_motor_encoder(2, self.robot.read_encoders()[1])
        self.encoder1=0
        self.encoder2=0
        
    def get_angle_parcouru(self):
        """ mise à jour de l'angle parcouru par le robot (adapter)
        """
        # Utilisation de la méthode get_motor_position pour simuler la mise à jour de l'angle
        ang_g, ang_d = self.robot.get_motor_position()
        new_g = ang_g - self.encoder1
        new_d = ang_d - self.encoder2
        # print(f"enco1:{ang_g} enco2:{ang_d}")
        dist_d = (new_d/360) * self.robot.WHEEL_CIRCUMFERENCE
        dist_g = (new_g/360) * self.robot.WHEEL_CIRCUMFERENCE
        self.encoder1 = ang_g
        self.encoder2 = ang_d
        #self.reset()
        #print(f"Mockup: Mise à jour de l'angle parcouru: {self.angle_parcouru} unités.")
        return math.degrees((dist_g-dist_d)/self.robot.WHEEL_BASE_WIDTH)

    def stop(self):
        """ Arrête le robot proxy"""
        self.robot.set_motor_dps(1, 0)
        self.robot.set_motor_dps(2, 0)
        print("Mockup: Arrêt du robot.")

    def get_image(self):
        img = self.robot.get_image()
        return img

    def reinit_dist(self):
        """ réinitialiser la distance parcourue par le adapter robot
        """
        self.distance_parcourue = 0
        print("Mockup: Réinitialisation de la distance parcourue.")

    def reinit_angle(self):
        """ réinitialiser l'angle parcouru par le adapter robot
        """
        self.angle_parcouru = 0
        print("Mockup: Réinitialisation de l'angle parcouru.")

    def reinit(self):
        """ réinitialise 
        """
        self.reinit_angle()
        self.reinit_dist()
        print("Mockup: Réinitialisation complète.")
