import math

class AdapterSimule:
    """Classe de l'adapter qui simule le comportement du robot réel"""
    def __init__(self, robot, environment):
        """Initialise l'adapter avec un robot réel et son environnement"""
        self.robot = robot
        self.environment = environment

        self.distance_parcourue = 0  # Distance totale parcourue, elle est mise a jour dans la fonction maj 
        self.angle_parcouru = 0      # RADIAN Angle total parcouru
       # self.tps_maj = 0             # Dernière mise à jour du temps

        self.x_prec = self.robot.x
        self.y_prec = self.robot.y

        self.or_prec = self.robot.orientation

        self.actif = True



    def set_vitesse(self, v_gauche, v_droite):
        """Définit les vitesses des deux roues"""
        self.robot.set_vitesse_roues(v_gauche, v_droite)

    def tourner(self):
        """Fait tourner le robot sur place à une vitesse donnée"""
        if self.angle_parcouru >= 0:
            self.robot.set_vitesse_roues(self.robot.vitesse_roue_gauche,-self.robot.vitesse_roue_droite)
        else:
            self.robot.set_vitesse_roues(-self.robot.vitesse_roue_gauche,self.robot.vitesse_roue_droite) 


    def get_dist_obstacle(self):
        """Renvoie la distance à l'obstacle le plus proche détecté par le capteur"""
        _, _, dist = self.robot.capteur.detecter_obstacle(self.environment) # on prend la distance a l'obstacle 
        return dist

    
    def get_distance_parcourue(self):
        """Met à jour la distance totale parcourue et la renvoie""" 
        distance= math.sqrt((self.robot.x - self.x_prec)**2 + (self.robot.y - self.y_prec)**2)
        self.distance_parcourue += distance
        self.x_prec=self.robot.x
        self.y_prec=self.robot.y
        return self.distance_parcourue
    
    def get_angle_parcouru(self):
        """Retourne l'angle total parcouru"""
        ang_g = self.robot.angle_gauche
        ang_d = self.robot.angle_droit

        dist_g = (ang_g / 360) * (2 * math.pi * self.robot.rayon_roue)
        dist_d = (ang_d / 360) * (2 * math.pi * self.robot.rayon_roue)

        angle_rad = (dist_g - dist_d) / self.robot.ecart_roue
        return math.degrees(angle_rad)


    def avancer(self):
        """Fait avancer le robot selon sa vitesse"""
        self.robot.aller_en_avant()
    
    def stop(self):
        """Arrête le robot"""
        self.robot.set_vitesse_roues(0, 0)
        self.actif = False

    def reinit_dist(self):
        """Réinitialise la distance parcourue"""
        self.distance_parcourue = 0

    def reinit_angle(self):
        """Réinitialise l'angle parcouru"""
        self.angle_parcouru = 0

    def reinit(self):
        """Réinitialise la distance et l'angle"""
        self.reinit_angle()
        self.reinit_dist()


    def rotation(self):
        """Met à jour l'orientation du robot en fonction de la vitesse des roues"""
        

   

    
