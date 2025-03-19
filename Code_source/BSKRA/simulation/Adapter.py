import time
import math

class Adapter:
    """Classe de l'adapter qui simule le comportement du robot réel"""
    def __init__(self, robot, environment):
        """Initialise l'adapter avec un robot réel et son environnement"""
        self.robot = robot
        self.environment = environment

        self.distance_parcourue = 0  # Distance totale parcourue, elle est mise a jour dans la fonction maj 
        self.angle_parcouru = 0      # RADIAN Angle total parcouru
        self.tps_maj = 0             # Dernière mise à jour du temps

        self.x_prec = self.robot.x
        self.y_prec = self.robot.y

        self.or_prec = self.robot.orientation

        self.actif = True



    def set_vitesse(self, v_gauche, v_droite):
        """Définit les vitesses des deux roues"""
        self.robot.set_vitesse_roues(v_gauche, v_droite)

    def tourner(self):
        """Fait tourner le robot sur place à une vitesse donnée"""
        self.set_vitesse(-self.robot.vitesse_roue_gauche, self.robot.vitesse_roue_droite)

    def get_dist_obstacle(self):
        """Renvoie la distance à l'obstacle le plus proche détecté par le capteur"""
        _, _, dist = self.robot.capteur.detecter_obstacle(self.environment) # on prend la distance a l'obstacle 
        return dist

    def get_distance_parcourue(self):
        """Retourne la distance totale parcourue""" 
        self.distance_parcourue += sqrt((self.robot.x - x_prec)**2 + (self.robot.y - y_prec)**2)
        return self.distance_parcourue
    
    def get_angle_parcouru(self):
        """Retourne l'angle total parcouru"""
        angle_prec = math.atan2(y_prec, x_prec)
        angle_actu = math.atan2(robot.self.y, robot.self.x)
        d_angle = angle_actu - angle-prec
        self.angle_parcouru += (d_angle + math.pi) % (2 * math.pi) - math.pi #normalisation 
        return self.angle_parcouru

    
    def maj(self):
        """Mise à jour de la distance et de l'angle parcourus"""
        tps0 = time.time()
        if self.tps_maj == 0:
            self.tps_maj = tps0
            return  # Pas de mise à jour à la première exécution

        tps_ecoule = tps0 - self.tps_maj
        self.tps_maj = tps0

        v_gauche = self.robot.vitesse_roue_gauche
        v_droite = self.robot.vitesse_roue_droite

        # Calcul de la distance parcourue pendant le temps écoulé
        dist = self.robot.rayon_roue * tps_ecoule * (v_droite + v_gauche) / 2
        self.distance_parcourue += dist

        # Calcul de l'angle parcouru pendant le temps écoulé
        delta_angle = (tps_ecoule * (v_droite - v_gauche) * self.robot.rayon_roue) / self.robot.ecart_roue
        self.angle_parcouru += math.degrees(delta_angle)

    
    def stop(self):
        """Arrête le robot"""
        self.robot.set_vitesse_roues(0, 0)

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


    def avancer(self):
        """Fait avancer le robot selon sa vitesse"""
        self.robot.aller_en_avant()

   

    
